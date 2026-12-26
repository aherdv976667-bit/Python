import psutil
import platform
print("Processor :",platform.processor())
print("Architechture :",platform.machine())
print("physical Core :",psutil.cpu_count(logical=False))
print("Logical Core :",psutil.cpu_count(logical=True))
