"""Shared BGE windowed embedding algorithm recovered from the CICS pilot."""
import numpy as np

DIMENSION = 384
MAX_INPUT = 512
WINDOW_STEP = 448
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
MODEL_ID = "Xenova/bge-small-en-v1.5"
MODEL_REVISION = "ea104dacec62c0de699686887e3f920caeb4f3e3"
TOKENIZER_REVISION = "5c38ec7c405ec4b44b94cc5a9bb96e735b38267a"

def matrix(session, tokenizer, inputs):
    source_ids = tokenizer.encode_batch(inputs, add_special_tokens=False)
    windows = []
    counts = []
    for row, encoded in enumerate(source_ids):
        tokens = encoded.ids
        count = 0
        for start in range(0, max(1, len(tokens)), WINDOW_STEP):
            piece = tokens[start:start + MAX_INPUT - 2]
            windows.append((row, [tokenizer.token_to_id("[CLS]"), *piece, tokenizer.token_to_id("[SEP]")]))
            count += 1
            if start + MAX_INPUT - 2 >= len(tokens):
                break
        counts.append(count)
    windows.sort(key=lambda item: (len(item[1]), item[0]))
    result = np.zeros((len(inputs), DIMENSION), dtype=np.float32)
    input_names = {entry.name for entry in session.get_inputs()}
    if not input_names <= {"input_ids", "attention_mask", "token_type_ids"}:
        raise ValueError("Unsupported model inputs")
    for start in range(0, len(windows), 16):
        batch = windows[start:start+16]
        shape = len(batch), max(len(ids) for _, ids in batch)
        ids = np.full(shape, tokenizer.token_to_id("[PAD]"), dtype=np.int64)
        mask = np.zeros(shape, dtype=np.int64)
        for index, (_, tokens) in enumerate(batch):
            ids[index, :len(tokens)] = tokens
            mask[index, :len(tokens)] = 1
        values = {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros(shape, dtype=np.int64)}
        hidden = session.run(None, {name: values[name] for name in input_names})[0]
        if hidden.ndim != 3 or hidden.shape[2] != DIMENSION:
            raise ValueError("Unexpected model output")
        vectors = hidden[:, 0, :]
        vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
        for (row, _), vector in zip(batch, vectors, strict=True):
            result[row] += vector
    result /= np.linalg.norm(result, axis=1, keepdims=True)
    if not np.isfinite(result).all() or not np.allclose(np.linalg.norm(result, axis=1), 1):
        raise ValueError("Invalid embedding vectors")
    return result.astype("<f4"), [len(x.ids) for x in source_ids], counts
