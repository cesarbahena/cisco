#!/bin/bash
# GNS3 Installation Script for Ubuntu 24.04
# Run with: chmod +x 01-install-gns3.sh && ./01-install-gns3.sh

set -e

echo "=== Adding GNS3 PPA ==="
sudo add-apt-repository -y ppa:gns3/ppa

echo "=== Updating package list ==="
sudo apt update

echo "=== Installing GNS3 GUI + Server ==="
sudo apt install -y gns3-gui gns3-server

echo "=== Installing Docker for container support ==="
sudo apt install -y docker.io
sudo systemctl enable docker
sudo systemctl start docker

echo "=== Adding user to required groups ==="
sudo usermod -aG ubridge $USER
sudo usermod -aG libvirt $USER
sudo usermod -aG kvm $USER
sudo usermod -aG docker $USER

echo "=== Installing Wireshark for packet capture ==="
sudo apt install -y wireshark
# Allow non-root capture
sudo dpkg-reconfigure wireshark-common
sudo usermod -aG wireshark $USER

echo ""
echo "==================================="
echo "Installation complete!"
echo "==================================="
echo ""
echo "IMPORTANT: Log out and log back in for group changes to take effect."
echo ""
echo "Then run: gns3"
echo ""
echo "First run setup:"
echo "1. Choose 'Run appliances on my local computer' (saves RAM)"
echo "2. Set local server path (default is fine)"
echo ""
