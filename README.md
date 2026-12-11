# compose-ports

A compose service that publishes a port on every interface, or mounts the docker socket. compose-ports prints the service and the line.

```
python compose-ports.py compose.yml
```

```
web:4 - 0.0.0.0:80:80
```

It reads one saved file. It does not talk to the docker daemon. Exit code is 1 when a line contains 0.0.0.0: or /var/run/docker.sock.

```
python test_compose-ports.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): The long ports: form, target and published as separate keys.
