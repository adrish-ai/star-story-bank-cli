---
title: "Zero-Downtime Payment Cache Failover Under 35k QPS"
date: "2026-09-14"
tags: [ownership, reliability, latency, redis]
principles: [dive-deep, ownership, bias-for-action]
---

### Situation
During a peak sale event, our primary Redis cluster suffered a zonal network partition that spiked checkout p99 latency to 1.4s.

### Task
I owned restoring checkout latency below 120ms while preserving strict payment idempotency with zero duplicate charges.

### Action
I rejected a full database-only fallback because Postgres saturated at 8k QPS. Instead, I shipped an emergency in-process LRU shield with a 15-second fail-open circuit breaker and led the cross-AZ Valkey failover with automated rollback hooks.

### Result
I cut checkout p99 back to 68ms within 18 minutes, prevented an estimated $420k in lost GMV, and reduced recurring cache cost by 28%.
