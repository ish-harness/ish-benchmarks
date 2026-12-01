---
name: websocket-heartbeat-sync
description: Manage resilient WebSocket connections, ping/pong heartbeats, reconnection backoff, and state recovery.
compatibility: python >= 3.10
metadata:
  category: networking
  tags: websocket, realtime, networking, heartbeat
---
# WebSocket Resilient Connection Standards
## Invariants:
1. Server and client must exchange ping/pong heartbeat frames every 30 seconds; terminate dead sockets on missing ack.
2. Reconnection logic must implement truncated exponential backoff with full jitter to avoid thundering herd.
3. Connection handshakes must authenticate via ephemeral ticket tokens, not permanent user passwords.
