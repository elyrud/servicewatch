# ServiceWatch

## HTTP 404 Test
With the local web server running, I requested `/does-not-exsist`. The TCP check reported `UP`, while the HTTP check reported `UNHEALTHY - HTTP 404 File not found`. 

This test shows that a server can accept connections even when the page being monitored is missing. 

ServiceWatch connected to the local server on port 8000. The server returned HTTP 404 because the requested page was missing. 


## HTTP 404 Test

![ServiceWatch terminal output showing TCP UP and HTTP 404 File not found](screenshots/http-404-test.png)
