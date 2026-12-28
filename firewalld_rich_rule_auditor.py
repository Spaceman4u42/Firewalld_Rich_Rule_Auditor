def main():
 import os,json
 print(json.dumps(dict(tool='Firewalld_Rich_Rule_Auditor',load=os.getloadavg())))
if __name__=="__main__": main()
