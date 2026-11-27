# Local env: the hands layer

A disposable place where a developer or an agent can run the whole system and prove a change.

```bash
./local-env/up.sh        # build and start everything (needs Docker)
./local-env/down.sh      # stop and remove it
```

No Docker? This starts the same thing with Python only:

```bash
pip install -r services/notes-service/requirements.txt
python3 local-env/up_no_docker.py
```

Either way:

- Console: http://localhost:8080
- API: http://localhost:8080/api (for example `/api/healthz`)

A laptop is the cheapest disposable environment, but not the only one. If your system cannot
run locally, the same layer can be a short-lived cloud environment per change, emulators for
cloud services, or mocks for hardware.
