# Lab 2 - RESTCONF URI bouwen

# 1. De losse onderdelen
host = "192.168.56.101"
restconf_root = "restconf"
module = "ietf-interfaces"
resource = "interfaces"

# 2. Samenstellen
resource_path = f"{module}:{resource}"
uri = f"https://{host}/{restconf_root}/data/{resource_path}"

# 3. Afdrukken
print("Host          :", host)
print("RESTCONF root :", restconf_root)
print("Resource      :", resource_path)
print("Volledige URI :", uri)
