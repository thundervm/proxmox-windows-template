import subprocess

def remove_drive():
    ps_cmd = f'''
    $driveLetter = (Get-Volume -FileSystemLabel "config-2").DriveLetter + ":"
    (New-Object -ComObject Shell.Application).NameSpace(17).ParseName($driveLetter).InvokeVerb("Eject")
    '''
    print(ps_cmd)
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    
remove_drive()
sys.exit(0)
