# ServiceWatch



## Testing ServiceWatch

I tested ServiceWatch against a local Python web server running at `127.0.0.1:8000`.

`python -m http.server 8000 --bind 127.0.0.1`

## HTTP 200 Test

With the local web server running, I requested `/`. The TCP check reported `UP`, and the HTTP check reported `UP - HTTP 200 OK`.

## HTTP 404 Test
With the local web server running, I requested `/does-not-exsist`. The TCP check reported `UP`, while the HTTP check reported `UNHEALTHY - HTTP 404 File not found`. 

This test shows that a server can accept connections even when the page being monitored is missing. 

ServiceWatch connected to the local server on port 8000. The server returned HTTP 404 because the requested page was missing. 

![ServiceWatch terminal output showing TCP UP and HTTP 404 File not found](screenshots/http-404-test.png)

## Server Down Test

I stopped the local web server and ran ServiceWatch again. Both checks reported `DOWN` because ServiceWatch could no longer connect to the server. 

![ServiceWatch terminal output showing TCP Down and HTTP request failed](screenshots/down-test.png)

## Continuous Monitoring Test

I ran `python servicewatch.py --interval 5` and left it running while I started the local web server in another terminal.

`-- interval 5` option tells ServiceWatch to run both checks straight away, then wait 5 seconds after each round before checking again. 

Both checks reported `UP` once the server was running. 

Then, I stopped the web server and both checks reported `DOWN` on the next round. 

## HTTP Status Alert Test

I ran `python servicewatch.py --interval 5` with the local web server running.

When I stopped the server, ServiceWatch showed an alert that the HTTP status changed from `UP` to `DOWN`. 

When I started the server again, it showed another alert that the status changed from `DOWN` to `UP`. 

![ServiceWatch terminal output showing HTTP status change alerts](screenshots/http-status-change-alert.png)