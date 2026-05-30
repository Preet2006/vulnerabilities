import os


def ping_host(host):
    cmd = "ping -c 1 " + host
    return os.system(cmd)
