SSLFOLDER = "reverse-proxy"
default_port = 8002
REDIRECT_TO_HTTPS = True
servers = [
    {"port": 8080, "ssl": False},
    {"port": 8443, "ssl": True},
]
url2port = {"humusmonitor.de":8002, "apistack.eu":8003, "fieldslope.apistack.eu": 8003, "email.apistack.eu": 9876, "captcha.apistack.eu":8050, "climateprojections.apistack.eu":8009}
