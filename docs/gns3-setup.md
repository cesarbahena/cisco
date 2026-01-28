# GNS3 Setup Documentation

## System Requirements Met
- Ubuntu 24.04 LTS
- CPU virtualization: Enabled (8 cores)
- RAM: 7.1GB (using local server to conserve memory)

## Installation Method
Using GNS3 PPA (official) with local server mode.

### Why Local Server vs GNS3 VM?
- **GNS3 VM**: Better isolation, required for IOU images, needs 2-4GB RAM
- **Local Server**: Lower overhead, sufficient for IOSv/Docker appliances

With 7GB RAM, local server is optimal.

## Post-Install Verification
```bash
# Check GNS3 server
gns3server --version

# Check Docker
docker --version

# Check groups (after re-login)
groups | grep -E "(ubridge|kvm|docker)"
```

## First Launch Configuration
1. Run `gns3`
2. Setup wizard: "Run appliances on my local computer"
3. Local server settings: defaults OK
4. Test: Create blank project, verify server connects

## Troubleshooting
- **Permission denied on /dev/kvm**: Re-login after install
- **ubridge errors**: `sudo apt install ubridge`
- **Server won't start**: Check `gns3server` runs in terminal

## Images Location
GNS3 stores images in: `~/GNS3/images/`
- IOS images: `~/GNS3/images/IOS/`
- QEMU images: `~/GNS3/images/QEMU/`
