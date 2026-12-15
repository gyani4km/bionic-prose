# Demo: a technical sample in Bold + Caps Hybrid

## Plain input

```text
The service reads incoming events from a message queue, validates each payload against the `events.v2` schema, and writes accepted records to a partitioned database table. Rejected events are routed to a dead-letter queue so engineers can inspect failures without blocking the main pipeline.

Latency stays low because the consumer batches writes and retries transient errors with exponential backoff. If the error rate exceeds the configured threshold, the circuit breaker opens and the service reports degraded health until the downstream dependency recovers.
```

## Rendered output

**T**he **SER**vice **RE**ads **INC**oming **EV**ents **FR**om a **MES**sage **QU**eue, **VAL**idates **EA**ch **PAY**load **AGA**inst **T**he `events.v2` **SC**hema, **A**nd **WR**ites **ACC**epted **REC**ords **T**o a **PARTI**tioned **DAT**abase **TA**ble. **REJ**ected **EV**ents **A**re **RO**uted **T**o a **DE**ad-**LE**tter **QU**eue **S**o **ENG**ineers **C**an **INS**pect **FAI**lures **WIT**hout **BLO**cking **T**he **MA**in **PIP**eline.

**LAT**ency **ST**ays **L**ow **BEC**ause **T**he **CON**sumer **BAT**ches **WR**ites **A**nd **RET**ries **TRA**nsient **ER**rors **WI**th **EXPON**ential **BAC**koff. **I**f **T**he **ER**ror **RA**te **EXC**eeds **T**he **CONFI**gured **THR**eshold, **T**he **CIR**cuit **BRE**aker **OP**ens **A**nd **T**he **SER**vice **REP**orts **DEG**raded **HE**alth **UN**til **T**he **DOWNS**tream **DEPEN**dency **REC**overs.

Note that `events.v2` (inline code) and the one-letter word "a" are left untouched.

## Raw prompt used

```text
bionic on

Rewrite the two paragraphs below in Bold + Caps Hybrid Bionic Reading using the bionic-reading skill. Keep inline code untouched.

<paragraph 1>
<paragraph 2>
```

Replace `<paragraph 1>` and `<paragraph 2>` with the plain input above.
