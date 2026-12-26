---
hostname: relay.example.invalid
description: TLS termination and reverse proxy
tags: [proxy, web]
status: pending
ssh: null
ip: 192.0.2.10
jump: null
auth: null
user: null
sudo: null
os: null
kernel: null
docker: null
driver: null
cpu: null
ram: null
gpus: []
disks: []
---
# Relay

## Host

Offline fixture. The reverse proxy terminates HTTPS for the catalog. No system facts have been collected.

## Network

The [border gateway](../README.md) forwards TCP 443 to `192.0.2.10`. Relay sends requests to [catalog](../catalog/README.md) over the same subnet.

## Ports

| Listener | Client | Expected behavior |
|---|---|---|
| TCP 443 | Gateway DNAT | `GET /items` returns the catalog response over HTTPS |

## Users and access

No login or live endpoint. Do not connect.

## Stacks

The [upstream definition](etc/nginx/conf.d/catalog.conf) mirrors `/etc/nginx/conf.d/catalog.conf`. The fictional TLS virtual host uses `proxy_pass http://catalog_backend;`. Certificate material and the rest of the virtual host are outside this exercise.
