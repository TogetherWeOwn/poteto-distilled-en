set -eu
cd "$RUNNER_TEMP"
curl -fsSL --retry 3 https://github.com/ggml-org/llama.cpp/releases/download/b13805/llama-b13805-bin-ubuntu-x64.tar.gz -o runtime.tgz
echo '6c2631f792b1e86b9da1f8b9863b8013029a0a435f6091ce5f2c0c598261fad4  runtime.tgz' | sha256sum -c -
tar xzf runtime.tgz
curl -fsSL --retry 3 'https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/resolve/a06e946bb6b655725eafa393f4a9745d460374c9/Qwen3-4B-Instruct-2507-Q4_K_M.gguf' -o translation.gguf
echo '3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597  translation.gguf' | sha256sum -c -
