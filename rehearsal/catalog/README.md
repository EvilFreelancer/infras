---
hostname: catalog.example.invalid
description: Internal item lookup API
tags: [web]
status: pending
ssh: null
ip: 192.0.2.20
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
# Catalog

## Host

Offline fixture. The catalog serves a read-only list of items. Runtime and hardware details are unknown.

## Network

`192.0.2.20` on the [rehearsal segment](../README.md). Only [relay](../relay/README.md) calls the API. The public name resolves to the border in this scenario, not to the application address.

## Ports

| Listener | Client | Expected behavior |
|---|---|---|
| TCP 8080 | Relay only | `GET /items` returns HTTP 200 and a JSON array |

## Users and access

No login or live endpoint. Do not connect.

## Stacks

The service reads `/etc/catalog/service.yaml` at startup. Compare its [listener](etc/catalog/service.yaml) with the [proxy upstream](../relay/etc/nginx/conf.d/catalog.conf) before proposing a port change.
