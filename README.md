# ServiceWatch

## Description 

ServiceWatch is a python command-line tool that checks whether a TCP port accepts connections and whether a web page returns `HTTP 200 OK`.

I built it to see the difference between a server being reachable and a specific page being available.

It can run both checks once or keep checking at a set interval. In continous mode, it prints an alert when the HTTP status changes, such as when the server goes down or comes back up.

## Why this matters

A server can accept connections even when the page that people need is missing. I saw this in my 404 test. The TCP check reported `UP`, but the HTTP check showed that the page was missing.

For example, an online shop's website might let customers browse products while the checkout page returns a `404`. Customers would not be able to place an order.

Running both checks helps to tell whether the server is reachable and whether the page that is being monitored is available.

The alerts also show when the HTTP status changes while ServiceWatch is running.

## What I have learned

I learned how to use Python sockets to check a TCP connection and how to send a HTTP request to check a page. Also, I learnt how to use `argparse` to change the host, port, path and interval from the terminal. 

`argeparse` unables the ability to use the same script with different settings. For example, if a report comes in that a page is unavailable, `--host`, `--port` and `--path` can be used to check the page without editing the script. `--interval 5` can be used to keep checking while the issue is being fixed and see an alert when the page starts returning `200 OK` again. 

For the alerts, I learned how to store the previous HTTP status and compare it with the latest result. I tested this by stopping and restarting my local web server and watching the ServiceWatch report both change. 

## How to run

You will need Python 3. Open a terminal in the Service Watch project folder.

To try it locally, start a test web server in one terminal and leave it running:

```powershell

python -m http.server 8000 --bind 127.0.0.1
```

In a second terminal, run ServiceWatch:

```powershell
python servicewatch.py
```

By default, this checks port `8000` and requests `/` on `127.0.0.1`.

To choose the host, port and page yourself use:

`--host`
`--port`
or
`--path`

For example:

```powershell
python servicewatch.py --host 127.0.0.1 --port 8000 --path /does-not-exsist
```

To keep monitoring, use `--interval`:

```powershell
python servicewatch.py --interval 5
```

This runs both checks straight away, then waits five seconds after each round before checking again. Press `Ctrl+C` in the ServiceWatch terminal to stop monitoring. 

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