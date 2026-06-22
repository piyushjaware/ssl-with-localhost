# SSL with Localhost

Set up HTTPS on localhost using `mkcert` and a small Python server.

Blog post: [SSL with Localhost](https://kuhudocs.notion.site/SSL-with-Localhost-382721b00ac980be8e96cf05599da5ee?source=copy_link)

## 1. Install mkcert

```bash
brew install mkcert
```

## 2. Trust the local certificate authority

```bash
mkcert -install
```

You may be asked for your Mac login password.

## 3. Generate localhost certificates

Run this in the project folder:

```bash
mkcert localhost 127.0.0.1
```

This creates:

- `localhost.pem`
- `localhost-key.pem`

## 4. Run the HTTPS server

```bash
make run
```

## 5. Test it

```bash
curl https://localhost
```
