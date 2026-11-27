## 描述 1

Read a background job: output since the previous read for stream jobs, or the result of a finished final-output job.

## 描述 2

Job id returned by the tool that started the background work.

## 描述 3

Block until the job finishes or the timeout expires; a timed-out wait leaves the job running. Defaults to false.

## 描述 4

Max wait in milliseconds with wait: true. Defaults to and is capped by configuration.

## 描述 5

List your background jobs (running and finished) with their ids, kinds, and statuses.

## 描述 6

Request cancellation of a running background job.

## 描述 7

Optional short reason, recorded in the log and forwarded to the job.
