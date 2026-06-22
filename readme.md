# SSL with Localhost

Set up HTTPS on localhost using `mkcert` and a small Python server.

Blog post: [SSL with Localhost](https://kuhudocs.notion.site/SSL-with-Localhost-382721b00ac980be8e96cf05599da5ee?source=copy_link)

## Screenshots

### Install the certificate tool (partial screenshot)

![Install mkcert](docs/img.png)

### Set up the trusted authority

![Setup trusted authority](docs/img_1.png)

### Generate the certificates

![Generate certificates](docs/img_2.png)

### Use the certificates in the server script

![Use certificates in script](docs/img_3.png)

### Localhost with SSL

![Localhost SSL result](docs/img_4.png)

## Steps

### 1. Install mkcert

```bash
brew install mkcert
```

### 2. Trust the local certificate authority

```bash
mkcert -install
```

You may be asked for your Mac login password.

### 3. Generate localhost certificates

Run this in the project folder:

```bash
mkcert localhost 127.0.0.1
```

This creates:

- `localhost.pem`
- `localhost-key.pem`

### 4. Run the HTTPS server

```bash
make run
```

### 5. Test it

```bash
curl https://localhost
```
