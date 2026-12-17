## Speech recognition

- Define the stages of the audio pipeline. These may include capture, decoding and normalization, recognition, transcript assembly, and output. Functions are sufficient for simple file processing. An engine interface helps when tests need a substitute or providers may change.
- Specify format, sample rate in Hz, channels, sample type, and time units at boundaries. Distinguish milliseconds, seconds, and sample indices. Check that timestamps after resampling still align with the original recording.
- In a stream, distinguish partial hypotheses from final text. Each partial update replaces the previous hypothesis for that segment. Define session identity, segment order, cancellation, and how to flush the remaining audio when the stream ends.
- Bound buffer growth for long recordings. If recognition falls behind, decide how to wait or report failure. Never discard audio silently. Release microphones, files, and compute resources at shutdown.
- Audio and transcripts may contain personal data. Use synthetic recordings and fictional phrases for development. Obtain the required permission before enabling microphones, sending data externally, storing recordings, or running paid recognition.

### Quick check

Feed the transcript assembler the partial events "goo" and "good", the final event "good morning", and a duplicate final event for the same segment. Expect one phrase. After a new session starts, a late event from the previous session must leave the result unchanged. For file input, check an empty or corrupt file. For model quality work, compare the same approved sample set with consistent text normalization. Plain text assembly tests need no model download.
