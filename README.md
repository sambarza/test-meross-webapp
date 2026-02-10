test-meross-webapp

What it does
------------

This repository provides a small Python script (`main.py`) that demonstrates how to authenticate with the Meross cloud, discover Meross devices on your account, read instantaneous power/consumption metrics from each device and perform basic control (the example turns channel 0 ON).

In short, running the project will:

- Log in to Meross using an email/password (via the `meross_iot` HTTP API client).
- Initialize a `MerossManager`, discover devices bound to the account and list them.
- For each discovered device: print name, type and online status, request an update, fetch instant metrics, and issue a `turn_on(channel=0)` command.
- Cleanly close the manager and log out of the HTTP API.

Important environment variables
-----------------------------

- `MEROSS_EMAIL` — Meross account email (preferred)
- `MEROSS_PASSWORD` — Meross account password (preferred)

If these are not set, `main.py` contains placeholder values that must be replaced.

Dependencies
------------

- `meross_iot` (the script imports `meross_iot.http_api.MerossHttpClient` and `meross_iot.manager.MerossManager`).

Quick start
-----------

1. Set the credentials in the environment (recommended):

  ```bash
  export MEROSS_EMAIL="your-email@example.com"
  export MEROSS_PASSWORD="your-password"
  ```

2. Install dependencies (example using pip):

  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  pip install meross_iot
  ```

3. Run the script:

  ```bash
  python main.py
  ```

Safety note
-----------

The example actively sends control commands to devices (`async_turn_on(channel=0)`). Run this only on accounts/devices where it is safe to change the device state. The code contains commented examples showing how to turn devices off and wait between operations.

Extending the project
---------------------

- Add CLI flags or a web UI around `MerossManager` to expose device lists and control endpoints.
- Persist metrics to a database or forward them to a monitoring system.
- Add tests and configuration management for multiple accounts.

Files of interest
-----------------

- `main.py` — example script that performs login, discovery, metrics read and a control action.
- `pyproject.toml` — project metadata / dependencies (if present).

License
-------

No license is included by default. Add a `LICENSE` file if you wish to publish under an open-source license.
