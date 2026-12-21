# open-delivery-zones

Choose the most specific delivery postal prefix.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `zone("01234", {"01":"outer","012":"inner"})` from app.py. Enter the postal code as a string to preserve leading zeroes. A missing match returns None.

## Limitations

ASCII numeric codes only. Prefixes approximate delivery boundaries.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
