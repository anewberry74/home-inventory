import uuid
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))

from sqlmodel import Session, create_engine, SQLModel
import models

engine = create_engine("sqlite:///data/inventory.db", connect_args={"check_same_thread": False})
SQLModel.metadata.create_all(engine)

devices = [
    models.Inventory(
        name="UDM Pro",
        hostname="udm-pro",
        ip="192.168.1.1",
        mac_address="78:45:58:a1:b2:c3",
        vlan=None,
        device_type="Router",
        role="Gateway / Firewall",
        location="Network Rack",
        url="https://192.168.1.1",
        notes="Unifi Dream Machine Pro, main gateway",
    ),
    models.Inventory(
        name="Core Switch",
        hostname="usw-pro-24",
        ip="192.168.1.2",
        mac_address="78:45:58:d4:e5:f6",
        vlan=None,
        device_type="Switch",
        role="Core Switch",
        location="Network Rack",
        url="https://192.168.1.2",
        notes="Unifi USW-Pro-24, 24 port managed switch",
    ),
    models.Inventory(
        name="Synology NAS",
        hostname="synology",
        ip="192.168.1.10",
        mac_address="00:11:32:aa:bb:cc",
        vlan=None,
        device_type="NAS",
        role="File Storage / Backup",
        location="Network Rack",
        url="http://192.168.1.10:5000",
        notes="DS923+, 4x4TB RAID5",
    ),
    models.Inventory(
        name="Pi-hole",
        hostname="pi-hole-01",
        ip="192.168.1.20",
        mac_address="b8:27:eb:4a:2c:11",
        vlan=None,
        device_type="SBC",
        role="DNS / Ad Block",
        location="Network Rack",
        url="http://192.168.1.20/admin",
        notes="Raspberry Pi 4 4GB, primary DNS",
    ),
    models.Inventory(
        name="Proxmox Host",
        hostname="pve01",
        ip="192.168.1.30",
        mac_address="ac:1f:6b:11:22:33",
        vlan=None,
        device_type="Server",
        role="Hypervisor",
        location="Server Rack U3",
        url="https://192.168.1.30:8006",
        notes="Dell R720, 128GB RAM, Proxmox 8.1",
    ),
    models.Inventory(
        name="Access Point - Living Room",
        hostname="uap-lr",
        ip="192.168.1.50",
        mac_address="78:45:58:cc:dd:ee",
        vlan=None,
        device_type="Access Point",
        role="WiFi",
        location="Living Room",
        url="https://192.168.1.50",
        notes="Unifi U6 Lite",
    ),
    models.Inventory(
        name="Samsung TV Living Room",
        hostname="SAMSUNG-F4A2",
        ip="192.168.1.101",
        mac_address="f4:a2:67:88:99:aa",
        vlan="20",
        device_type="TV",
        role="Media",
        location="Living Room",
        url=None,
        notes="Samsung QN90B 65\", IoT VLAN",
    ),
    models.Inventory(
        name="iPhone - Aaron",
        hostname=None,
        ip="192.168.1.110",
        mac_address="a2:b3:c4:d5:e6:f7",
        vlan=None,
        device_type="Mobile",
        role="Personal Device",
        location="Mobile",
        url=None,
        notes="iPhone 15 Pro",
    ),
    models.Inventory(
        name="MacBook Pro",
        hostname="aarons-mbp",
        ip="192.168.1.120",
        mac_address="3c:22:fb:11:22:33",
        vlan=None,
        device_type="Laptop",
        role="Workstation",
        location="Office",
        url=None,
        notes="M3 Pro, 36GB",
    ),
    models.Inventory(
        name="HP LaserJet",
        hostname="hp-laserjet",
        ip="192.168.1.200",
        mac_address="30:8d:99:aa:bb:cc",
        vlan="20",
        device_type="Printer",
        role="Printer",
        location="Office",
        url="http://192.168.1.200",
        notes="HP LaserJet Pro M404n, IoT VLAN",
    ),
]

with Session(engine) as session:
    for device in devices:
        session.add(device)
    session.commit()
    print(f"Inserted {len(devices)} devices.")
