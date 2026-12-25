# Running the lab on a server

This runs OpenCode in a container with every tool at a fixed version, and you use it from a browser. The steps are for Unraid. Any 64-bit Intel or AMD computer with Docker works the same way with other folders.

The image takes about 7 GB, so check that Unraid's Docker storage has room.

## Set up once

Open Unraid's terminal.

1. Make the folder and download the project:

```bash
mkdir -p /mnt/user/appdata/ftc-robot-lab/config && chown -R 99:100 /mnt/user/appdata/ftc-robot-lab
```

```bash
docker run --rm --user 99:100 -v /mnt/user/appdata/ftc-robot-lab:/git alpine/git clone -b claude/sharp-tesla-kkltf4 https://github.com/john-j-oneill/hondar-kutxa.git repo
```

2. Build the image:

```bash
docker build -t ftc-robot-lab /mnt/user/appdata/ftc-robot-lab/repo/ftc-robot-lab/container
```

3. Create `/mnt/user/appdata/ftc-robot-lab/lab.env` with a password of your own. The model lines are optional, and are written `provider/model`:

```
OPENCODE_SERVER_PASSWORD=choose-a-long-password
LAB_MODEL_MAIN=
LAB_MODEL_SMALL=
LAB_MODEL_MEDIUM=
LAB_MODEL_LARGE=
```

4. Copy the game manual to `repo/ftc-robot-lab/games/<GAME>/manual.pdf`. It isn't in the repository.

5. Check the tools. Every line should say `ok`. It takes a few minutes:

```bash
docker run --rm --user 99:100 -v /mnt/user/appdata/ftc-robot-lab/repo:/work -v /mnt/user/appdata/ftc-robot-lab/config:/config ftc-robot-lab python scripts/selfcheck.py
```

6. Start it:

```bash
docker run -d --init --name ftc-robot-lab --restart unless-stopped --user 99:100 -p 4096:4096 --env-file /mnt/user/appdata/ftc-robot-lab/lab.env -v /mnt/user/appdata/ftc-robot-lab/repo:/work -v /mnt/user/appdata/ftc-robot-lab/config:/config ftc-robot-lab
```

Open `http://<server>:4096`, log in as `opencode` with your password, and open the project folder `/work/ftc-robot-lab`. Add your model accounts in OpenCode's settings. They're saved in `config/`, outside the repository.

## Start a run

`../README.md` has the prompts. Use a new OpenCode session for each stage. To run an example team again, copy its brief to a new team named after the model, and use that name as `TEAM`. The earlier results stay, and nothing is overwritten:

```bash
cd /mnt/user/appdata/ftc-robot-lab/repo/ftc-robot-lab/teams && mkdir rookie-mymodel && cp rookie/* rookie-mymodel/
```

Stage 6 downloads the FTC SDK and stage 4 the vendors' part files, so the container needs the internet.

## Run every stage without stopping

This approves everything for you, including web searches, and goes through all seven stages. Finish part A of stage 1 first. Stop the normal container, so only one copy of OpenCode uses the saved sessions, then:

```bash
docker stop ftc-robot-lab
```

```bash
docker run -d --init --name ftc-unattended --user 99:100 --env-file /mnt/user/appdata/ftc-robot-lab/lab.env -v /mnt/user/appdata/ftc-robot-lab/repo:/work -v /mnt/user/appdata/ftc-robot-lab/config:/config ftc-robot-lab python scripts/unattended.py rookie-mymodel biobuzz
```

`docker logs -f ftc-unattended` shows progress. If it stops, `docker start ftc-unattended` carries on from the stage it was in. Copies of the team's folder after each stage are in `config/unattended/`. When it's done, `docker start ftc-robot-lab` lets you read the sessions in the browser. It never commits or tidies up.

## Update to a newer version

```bash
docker run --rm --user 99:100 -v /mnt/user/appdata/ftc-robot-lab/repo:/git alpine/git pull
```

Then repeat step 2, run `docker rm -f ftc-robot-lab`, and repeat step 6.

## Trying other models

Change the model lines in `lab.env`, remove the container with `docker rm -f ftc-robot-lab`, and run step 6 again. Restarting it isn't enough, because Docker reads that file only when it creates the container.

- **Main** runs the whole process and talks to you. Use a strong model.
- **Small, medium and large** are the agents marked haiku, sonnet and opus.
- Main and many of the medium agents look at pictures, so both need a model that can read images.

To compare models, give each its own team, such as `rookie-mymodel`. The agents are told not to open other teams' folders, but nothing stops them. For a strict comparison, use a separate copy of the project with the other results removed.

## Good to know

- **Keep it on your home network.** Anyone with the password can run commands in the container. Use a VPN from outside, not a forwarded port.
- The container can only change the two folders mapped into it.
- It can't push to GitHub until you give it a login.
- Web searches and pages ask you first, and the agent waits until you answer. They go through OpenCode's own search service, not yet tried here.
- To change a tool version, edit `Dockerfile` or `requirements.in`, build again, and run the self-check. `requirements.txt` is made from `requirements.in` with `uv pip compile --python-version 3.13 --python-platform x86_64-manylinux_2_28 --generate-hashes`.
