import threading, nmap, ipaddress, re

#Done by SakaiYume - github

port_min = 0
port_max = 65535
#port range regular expression
port_range_expression = re.compile("([0-9]+)-([0-9]+)")

#Validating ipv4 address
while True:
    ip_address = input("Please enter an Ipv4 Address: ")
    try:
        ip_address_validation = ipaddress.ip_address(ip_address)
        print("Thank you for entering an Ipv4 Address.")
        break
    except:
        print("Invalid Ipv4 Address.")



#Validating port range
while True:
    port_range = input("Please enter a range of ports in the format; x-x (e.g 25-60): ")
    try:
        #Removes any white spaces entered and searches for the pattern in the input.
        port_range_validation = port_range_expression.search(port_range.replace(" ", ""))
        #Lower Port Range
        LPR = int(port_range_validation.group(1))
        #Higher Port Range
        HPR = int(port_range_validation.group(2))
        #Checks if LPR is higher than HPR
        if LPR > HPR:
            print("Invalid Port Range.")
            continue
        else:
            print("Thank you for entering the Port Range.")
            break
    except:
        print("Invalid Port Range.")
#defining nmap port scanner
nmscan = nmap.PortScanner()

#Port Range
PR = HPR - LPR

#Port Range Quotient
PRQ = PR//4

#Dictionary of results
Results = {}

def one(ip_address, LPR, HPR, PRQ):
    for port in range(LPR, LPR + PRQ):
        try:
            global Results
            Result = nmscan.scan(ip_address, str(port))
            Results[port] = Result['scan'][ip_address]['tcp'][port]['state']
        except:
                print(f"Cannot scan port {port}")
    
def two(ip_address, LPR, HPR, PRQ):
    for port in range(LPR + PRQ, LPR + (PRQ * 2)):
        try:
            global Results
            Result = nmscan.scan(ip_address, str(port))
            Results[port] = Result['scan'][ip_address]['tcp'][port]['state']
        except:
                print(f"Cannot scan port {port}")

def three(ip_address, LPR, HPR, PRQ):
    for port in range(LPR + (PRQ * 2), LPR + (PRQ * 3)):
        try:
            global Results
            Result = nmscan.scan(ip_address, str(port))
            Results[port] = Result['scan'][ip_address]['tcp'][port]['state']
        except:
                print(f"Cannot scan port {port}")

def four(ip_address, LPR, HPR, PRQ):

    for port in range(LPR + (PRQ * 3), HPR + 1):
        try:
            global Results
            Result = nmscan.scan(ip_address, str(port))
            Results[port] = Result['scan'][ip_address]['tcp'][port]['state']
        except:
                print(f"Cannot scan port {port}")

def single(ip_address, LPR, HPR):
        for port in range(LPR, HPR + 1):
            try:
                global Results
                Result = nmscan.scan(ip_address, str(port))
                Results[port] = Result['scan'][ip_address]['tcp'][port]['state']
            except:
                print(f"Cannot scan port {port}")
if PR < 4:
    single(ip_address, LPR, HPR)
    Results = dict(sorted(Results.items()))
    for port in Results:
        print(f"Port {port} is {Results[port]}")
else:
    T1 = threading.Thread(target = one, args = (ip_address, LPR, HPR, PRQ))
    T2 = threading.Thread(target = two, args = (ip_address, LPR, HPR, PRQ))
    T3 = threading.Thread(target = three, args = (ip_address, LPR, HPR, PRQ))
    T4 = threading.Thread(target = four, args = (ip_address, LPR, HPR, PRQ))

    T1.start()
    T2.start()
    T3.start()
    T4.start()

    T1.join()
    T2.join()
    T3.join()
    T4.join()

    Results = dict(sorted(Results.items()))
    for port in Results:
        print(f"Port {port} is {Results[port]}")

    
    



    
