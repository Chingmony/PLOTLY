import dpkt, time
from datetime import datetime
import chart_studio.plotly as py
from plotly.graph_objs import Scatter, Data

# Path to your existing PCAP file
filename = 'example.pcap'

# -----------------------------
# Step 1: Parse FTP packets using dpkt
# -----------------------------
full_datetime_list = []
dates = []

with open(filename, "rb") as f:
    pcap = dpkt.pcap.Reader(f)
    for ts, pkt in pcap:
        try:
            eth = dpkt.ethernet.Ethernet(pkt)
            if eth.type != dpkt.ethernet.ETH_TYPE_IP:
                continue
            ip = eth.data
            tcp = ip.data
            if ip.p not in (dpkt.ip.IP_PROTO_TCP, dpkt.ip.IP_PROTO_UDP):
                continue
            # FTP packets (port 21)
            if tcp.dport == 21 or tcp.sport == 21:
                full_datetime_list.append((ts, str(time.ctime(ts))))
        except:
            continue

# -----------------------------
# Step 2: Build unique sorted dates
# -----------------------------
for t, d in full_datetime_list:
    if d not in dates:
        dates.append(d)

dates.sort(key=lambda date: datetime.strptime(date, "%a %b %d %H:%M:%S %Y"))

# -----------------------------
# Step 3: Count packets per date
# -----------------------------
datecount = []
for d in dates:
    counter = 0
    for d1 in full_datetime_list:
        if d1[1] == d:
            counter += 1
    datecount.append(counter)

# -----------------------------
# Step 4: Upload scatter plot to Plotly
# # -----------------------------
# data = Data([Scatter(x=dates, y=datecount)])
# plot_url = py.plot(data, filename='FTP Requests')

traces = [Scatter(x=dates, y=datecount)]
plot_url = py.plot(traces, filename='FTP Requests')
print("Your graph is here:", plot_url)
