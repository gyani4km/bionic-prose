# Demo: a technical sample in Bold + Caps Hybrid

## Plain input

```text
The service reads incoming events from a message queue, validates each payload against the `events.v2` schema, and writes accepted records to a partitioned table.

Latency stays low because the consumer batches writes and retries transient errors with exponential backoff. If the error rate exceeds the configured threshold, the pipeline pauses and alerts the on-call engineer.
```

## Rendered output

**T**he **SER**vice **RE**ads **INC**oming **EV**ents **FR**om a **MES**sage **QU**eue, **VAL**idates **EA**ch **PAY**load **AGA**inst **T**he `events.v2` **SC**hema, **A**nd **WR**ites **ACC**epted **REC**ords **T**o a **PARTI**tioned **TA**ble.

**LAT**ency **ST**ays **L**ow **BEC**ause **T**he **CON**sumer **BAT**ches **WR**ites **A**nd **RET**ries **TRA**nsient **ER**rors **WI**th **EXPON**ential **BAC**koff. **I**f **T**he **ER**ror **RA**te **EXC**eeds **T**he **CONFI**gured **THR**eshold, **T**he **PIP**eline **PA**uses **A**nd **AL**erts **T**he **O**n-**CA**ll **ENG**ineer.

Note that `events.v2` (inline code) and the one-letter word "a" are left untouched.

## Light mode (function words stay plain)

The **SER**vice **RE**ads **INC**oming **EV**ents from a **MES**sage **QU**eue, **VAL**idates **EA**ch **PAY**load **AGA**inst the `events.v2` **SC**hema, and **WR**ites **ACC**epted **REC**ords to a **PARTI**tioned **TA**ble.

**LAT**ency **ST**ays **L**ow **BEC**ause the **CON**sumer **BAT**ches **WR**ites and **RET**ries **TRA**nsient **ER**rors with **EXPON**ential **BAC**koff. **I**f the **ER**ror **RA**te **EXC**eeds the **CONFI**gured **THR**eshold, the **PIP**eline **PA**uses and **AL**erts the on-**CA**ll **ENG**ineer.

## Raw prompt used

```text
bionic on

Rewrite the two paragraphs below in Bold + Caps Hybrid using the bionic-prose skill. Keep inline code untouched.

<paragraph 1>
<paragraph 2>
```

Replace `<paragraph 1>` and `<paragraph 2>` with the plain input above.
