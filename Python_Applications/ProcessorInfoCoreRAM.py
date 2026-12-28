import psutil
import platform
print("Processor :",platform.processor())
print("Architechture :",platform.machine())
print("physical Core :",psutil.cpu_count(logical=False))
print("Logical Core :",psutil.cpu_count(logical=True))

RAM  = psutil.virtual_memory()
print("Total RAM :",RAM.total / (1024 ** 3),"GB")

HDD = psutil.disk_usage("/")
print("Total Diskk Size",HDD.total/(1024 ** 3))
print("Used Diskk Size",HDD.used/(1024 ** 3))
print("Free Diskk Size",HDD.free/(1024 ** 3))



