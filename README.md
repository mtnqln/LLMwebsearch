# Websearch tool for LLMs

Simple project to create a websearch tool for llm.
It is mostly based on [Obscura](https://github.com/h4ckf0r0day/obscura)
Make sure it is installed in the repository : 

``` 
# Linux x86_64
curl -LO https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz
tar xzf obscura-x86_64-linux.tar.gz

# macOS Apple Silicon
curl -LO https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-aarch64-macos.tar.gz
tar xzf obscura-aarch64-macos.tar.gz
```

### Example

Start the server : `uv run main.py`

Test the server : 
```
❯ curl -i --header "Content-Type: application/json" \
        --request POST \
        --data '{"question":"Who won the 2024/2025 UEFA Champions League"}' \
        http://localhost:5000/websearch/
 ```