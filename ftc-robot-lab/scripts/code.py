#!/usr/bin/env python3
"""Compile a robot's Java against the real FTC SDK, and run its tests on a pretend robot.

    python3 scripts/code.py <folder with TeamCode/ and sim/> [--only NAME]    compile, check, test
    python3 scripts/code.py --sdk                                              only fetch the SDK
    python3 scripts/code.py --show CLASS                                       an SDK class's public methods and fields

Exits 1 on any problem. --only runs just the tests whose class name contains NAME. The SDK goes in inventory/sdk/,
which Git ignores. To move to a new SDK, change SDK and the hashes. Needs a JDK. pipeline/code-format.md has the rules.
"""
import hashlib, os, re, subprocess, sys, tempfile, urllib.request, zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SDK = "12.0.0"
MAVEN = "https://maven-central.storage-download.googleapis.com/maven2/"      # Google's mirror of Maven Central
FILES = {        # name: (path, sha256). android.jar is a stand-in for the phone's classes, used only here.
    "RobotCore": (f"org/firstinspires/ftc/RobotCore/{SDK}/RobotCore-{SDK}.aar", "9962d23f3c17de03f93ae7509ddab7a92fdccd9acdcf9d7bf9d3de0b5f0ee3eb"),
    "Hardware": (f"org/firstinspires/ftc/Hardware/{SDK}/Hardware-{SDK}.aar", "aac18059bb25bcd839c2ecd58b1cd3a320a9deec7515ab1182fc0b02b9b19613"),
    "Vision": (f"org/firstinspires/ftc/Vision/{SDK}/Vision-{SDK}.aar", "96a2a8d0c1071612d1656dcf6e90dafc3863ec1f31a5017152e2f66725a536f4"),
    "FtcCommon": (f"org/firstinspires/ftc/FtcCommon/{SDK}/FtcCommon-{SDK}.aar", "9a59782b3c1e25d627134b65314a8f5ed1b97e8cc3a711269e86a0d5fbc7da2a"),
    "threetenbp": ("org/threeten/threetenbp/1.5.1/threetenbp-1.5.1.jar", "4342ee04d87040f71b0aa9188ee960780ef2da734e32a8d43a522a580b5e0f3b"),
    "android": ("org/robolectric/android-all/9plus-robolectric-5616371/android-all-9plus-robolectric-5616371.jar",
                "fc3982edc27f343007378edc41a9d6c8a2f43efa04f30961a769097fbef24fe4"),
}
# The robot must not wait or read a clock of its own: the test clock can't reach those, and waiting blocks Stop.
BANNED = {r"\bLinearOpMode\b": "use OpMode", r"\bsleep\s*\(": "use the time field", r"\bThread\b": "no threads", r"\bElapsedTime\b": "use the time field",
          r"\bnanoTime\b|\bcurrentTimeMillis\b|\bgetRuntime\b": "use the time field", r"\bwaitForStart\b": "use OpMode"}
ENV = {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}


def fetch(name):
    path, sha = FILES[name]
    jar = ROOT / "inventory/sdk" / SDK / f"{name}.jar"
    if jar.exists():
        return jar
    jar.parent.mkdir(parents=True, exist_ok=True)
    data = urllib.request.urlopen(MAVEN + path, timeout=100).read()
    if hashlib.sha256(data).hexdigest() != sha:
        sys.exit(f"{path} isn't the file this script expects")
    tmp = jar.with_suffix(f".{os.getpid()}")
    tmp.write_bytes(data)
    if path.endswith(".aar"):
        with zipfile.ZipFile(tmp) as z:
            data = z.read("classes.jar")
        tmp.write_bytes(data)
    tmp.replace(jar)
    return jar


def java(*cmd):
    try:
        return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env=ENV, timeout=300)
    except OSError:
        sys.exit("needs a JDK (java and javac), 11 or newer")


def names(files):
    out = []
    for f in files:
        pkg = re.search(r"^\s*package\s+([\w.]+)\s*;", f.read_text(), re.M)
        out.append((pkg[1] + "." if pkg else "") + f.stem)
    return out


def main(a):
    with ThreadPoolExecutor(6) as pool:
        jars = list(pool.map(fetch, FILES))
    cp = os.pathsep.join(map(str, jars))
    if a[0] == "--sdk":
        return print(f"FTC SDK {SDK} is in {jars[0].parent}")
    if a[0] == "--show":
        r = java("javap", "-public", "-cp", cp, a[1])
        return print(r.stdout or r.stderr)

    folder = Path(a[0]).resolve()
    only = a[a.index("--only") + 1] if "--only" in a else ""
    main_src = sorted((folder / "TeamCode/src/main/java").rglob("*.java"))
    tests = sorted((folder / "sim").rglob("*.java"))
    configs = sorted((folder / "TeamCode/src/main/res/xml").glob("*.xml"))
    bad = []
    if not main_src or len(configs) != 1:
        sys.exit("needs TeamCode/src/main/java/ with code, and one configuration file in TeamCode/src/main/res/xml/")

    used = set()
    for f in main_src:
        code = re.sub(r'//[^\n]*|/\*.*?\*/', lambda m: "\n" * m[0].count("\n"), f.read_text(), flags=re.S)
        for pat, why in BANNED.items():
            for m in re.finditer(pat, code):
                bad.append(f"{f.name}:{code.count(chr(10), 0, m.start()) + 1}: {m[0].strip('( ')} isn't allowed: {why}")
        used |= set(re.findall(r'"([^"\n]*)"', code))
    known = b""
    for j in jars[:4]:
        with zipfile.ZipFile(j) as z:
            known += b"".join(z.read(n) for n in z.namelist() if n.endswith(".class"))
    ports = {}
    for hub in ET.parse(configs[0]).getroot().iter("LynxModule"):
        for d in hub.iter():
            if d is hub:
                continue
            if len(d.tag).to_bytes(2, "big") + d.tag.encode() not in known:      # how a class file stores a name
                bad.append(f"{configs[0].name}: the SDK has no device type {d.tag}")
            kind = next((k for k in ("motor", "servo", "digital", "analog") if k in d.tag.lower()), "i2c")
            spot = (hub.get("name"), kind, d.get("bus") if kind == "i2c" else None, d.get("port"))
            if spot in ports and kind != "i2c":
                bad.append(f"{configs[0].name}: {d.get('name')} and {ports[spot]} share {spot[0]} {kind} port {spot[3]}")
            ports[spot] = d.get("name")
            if d.get("name") not in used:
                bad.append(f"{configs[0].name}: {d.get('name')} is configured, but no code uses that name")

    with tempfile.TemporaryDirectory() as t:
        # the robot's code on its own first, at the level the robot's Android build uses
        for what, files, extra in (("robot", main_src, ""), ("tests", sorted((ROOT / "scripts/ftcsim").glob("*.java")) + tests, os.pathsep + t)):
            r = java("javac", "--release", "8", "-Xlint:all,-options,-classfile,-processing,-path", "-proc:none", "-d", t, "-cp", cp + extra, *files)
            if r.returncode:
                print(r.stderr.replace(str(folder) + "/", ""))
                sys.exit(f"the {what} code doesn't compile")
            if r.stderr.strip() and what == "robot":
                print(r.stderr.replace(str(folder) + "/", ""))
        run = [n for n in names(tests) + names(main_src) if only in n]
        r = java("java", "-cp", t + os.pathsep + cp, "ftcsim.Run", configs[0], *run)
        print(r.stdout + r.stderr[-3000:])
        if r.returncode:
            bad.append("tests failed")
    for b in bad:
        print("PROBLEM", b)
    print(f"{len(main_src)} files, {sum(len(f.read_text().splitlines()) for f in main_src)} lines, SDK {SDK}, {len(bad)} problems")
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
