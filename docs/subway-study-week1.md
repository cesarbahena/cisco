# Subway Study Guide - Week 1

## 📱 Videos (download for offline)

### Day 1-2: Why Network Automation?
- **Kirk Byers - Network Automation intro** (15 min)
  https://www.youtube.com/watch?v=Ej3KDP7Fj7I

### Day 3-4: VLANs Explained
- **NetworkChuck - VLANs Explained** (12 min)
  https://www.youtube.com/watch?v=jC6MJTh9fRE

### Day 5-6: OSPF Made Simple
- **NetworkChuck - OSPF Explained** (18 min)
  https://www.youtube.com/watch?v=kfvJ8QVJscc

---

## 📖 Quick Read: Key Concepts

### Why VLANs? (Interview answer)
"VLANs segment a physical switch into multiple broadcast domains. This provides:
- **Security**: Isolate sensitive traffic (finance, HR)
- **Performance**: Reduce broadcast storms
- **Flexibility**: Group users logically, not physically"

### Trunk vs Access Port
- **Access port**: Carries ONE VLAN (connects to end devices)
- **Trunk port**: Carries MULTIPLE VLANs with 802.1Q tags (connects switches)

### Why OSPF over static routes?
- **Scalability**: 100+ routes = nightmare manually
- **Convergence**: Link dies → OSPF recalculates automatically
- **Less human error**: No manual route updates

### OSPF Key Terms
- **Neighbor**: Router you exchange routes with
- **Area**: Group of routers (Area 0 = backbone, always needed)
- **LSA**: "Hey, here's what I can reach"
- **Cost**: Lower = better path (based on bandwidth)

---

## 🎯 CLI Commands to Memorize

### Switching
```
show vlan brief              # See all VLANs
show interfaces trunk        # See trunk ports
show mac address-table       # Where is this MAC?
```

### Routing
```
show ip route                # Routing table
show ip ospf neighbor        # OSPF peers
show ip interface brief      # Interface IPs + status
```

### Troubleshooting
```
ping X.X.X.X                 # Basic connectivity
traceroute X.X.X.X           # Path to destination
show running-config          # Current config
show log                     # Recent events
```

---

## 💡 Interview Framing

When asked "why network automation?":

> "Manual CLI configuration doesn't scale. With 500 switches, a VLAN change takes days and introduces human error. With Python + netmiko, same change takes minutes with consistent results. Plus version control, rollback capability, and audit trails."

---

## 🔗 Offline Reading

Save these tabs:
1. Cisco CLI reference: https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref.html
2. OSPF deep dive: https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/7039-1.html

---

## Tomorrow's Hands-On Preview

When you get home, you'll:
1. Run GNS3 install script
2. First lab: Create router, test console
3. Start building mental map of Cisco CLI

The concepts you learn today → you'll configure tonight.
