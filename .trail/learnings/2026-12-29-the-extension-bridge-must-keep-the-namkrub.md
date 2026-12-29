---
title: "The extension bridge must keep the page's request id when relaying replies"
author: Namkrub
date: 2026-12-29
branch: main
cost: { minutes: 13, tokens: 58491 }
id: l-aa320d0e
scope: repo
status: active
src: agent
touches:
  - browser-extension/bridge.js
---

## Decided
In browser-extension/bridge.js, spread the host reply first and set `linuxPasskey` and `id` after it. The native reply carries its own `id`, which overwrote the page's one: get() and isUserVerifyingPlatformAuthenticatorAvailable() never resolved and Stripe's sign-in spun forever. Ids only matched by chance in the first tab.

## Tried and ruled out
Blaming the passkey service's virtual security key, and missing Stripe credentials: neither caused the hang.

## Watch out
tests/test_browser_bridge.cjs covers bridge.js (run by make lint). Load unpacked from the repo folder to test; /usr/share holds the installed copy.
