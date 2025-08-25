import wmi
import subprocess
import ctypes
import ipaddress
from loguru import logger as log
import sys


def get_connected_physical_wired_interface():
    c = wmi.WMI()
    connected_ifaces = []
    for adapter in c.Win32_NetworkAdapter():
        # 检查必要属性是否存在
        has_physical_adapter = hasattr(adapter, 'PhysicalAdapter')
        has_net_connection_status = hasattr(adapter, 'NetConnectionStatus')
        has_mac_address = hasattr(adapter, 'MACAddress')
        has_pnp_device_id = hasattr(adapter, 'PNPDeviceID')
        # 检查 PNPDeviceID 是否存在且不为 None，再判断是否以 "PCI" 开头
        if_startwith_PCI = has_pnp_device_id and adapter.PNPDeviceID and adapter.PNPDeviceID.startswith("PCI")

        # 检查是否为物理适配器、已连接、有 MAC 地址且为以太网连接
        if (has_physical_adapter and adapter.PhysicalAdapter and
                has_net_connection_status and adapter.NetConnectionStatus == 2 and
                has_mac_address and adapter.MACAddress and if_startwith_PCI):
            ip_addresses = []
            try:
                for config in adapter.associators(wmi_result_class="Win32_NetworkAdapterConfiguration"):
                    if config.IPEnabled and config.IPAddress:
                        for ip in config.IPAddress:
                            try:
                                # 尝试将 IP 地址解析为 IPv4 地址
                                ip_obj = ipaddress.IPv4Address(ip)
                                ip_addresses.append(str(ip_obj))
                            except ipaddress.AddressValueError:
                                # 若解析失败，说明不是 IPv4 地址，跳过
                                continue
            except Exception as e:
                print(f"获取 IP 地址时出错: {e}")
            connected_ifaces.append({
                "Name": adapter.Name if hasattr(adapter, 'Name') else "Unknown",
                "ConnectionName": adapter.NetConnectionID if hasattr(adapter, 'NetConnectionID') else "Unknown",
                "MAC": adapter.MACAddress,
                "GUID": adapter.GUID if hasattr(adapter, 'GUID') else "Unknown",
                "IP": ip_addresses
            })
    return connected_ifaces


def set_static_ip(iface_name, static_ip='192.168.1.253', mask="255.255.255.0"):
    if not ctypes.windll.shell32.IsUserAnAdmin():
        return {'success': False, 'message': '需要管理员权限'}

    try:
        cmd = f'netsh interface ip set address name="{iface_name}" source=static addr={static_ip} mask={mask}'
        result = subprocess.run(cmd, check=True, text=True, capture_output=True)
        return {'success': True, 'message': 'IP设置成功'}
    except subprocess.CalledProcessError as e:
        return {'success': False, 'message': f'命令执行失败: {e.stderr.strip()}'}
    except Exception as e:
        return {'success': False, 'message': f'未知错误: {str(e)}'}
