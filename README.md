# Moto duplicate server header reproduction

In one terminal run `uv run moto_server`

In another run `uv run main.py`

And get this error:

```
botocore.exceptions.HTTPClientError: An HTTP Client raised an unhandled exception: 400, message="Duplicate 'Server' header found.", url='http://localhost:5000/'
```
