# Hybrid-DDoS-detection-and-mitigation-system

A **real-time, hybrid DDoS detection and mitigation system** that combines fast statistical threshold detection with **unsupervised machine learning** to identify abnormal network behavior and automatically block malicious traffic.

The system is designed to operate without requiring pre-labeled attack datasets. Instead, it first learns a baseline of **normal network traffic** from the deployment environment, then uses an **Isolation Forest** model to identify deviations from that baseline.

### Architecture

The system operates in two main phases:

**1. Offline Phase — Baseline Learning**
- Captures legitimate network traffic using **Scapy**
- Extracts statistical traffic features
- Stores normal traffic features in `normal_features.csv`
- Trains an **Isolation Forest** anomaly detection model
- Saves the trained model as `ddos_model.pkl`

**2. Online Phase — Detection & Mitigation**
- Continuously monitors live network traffic
- Extracts features such as:
  - Packets per second (PPS)
  - Unique source IPs
  - TCP SYN rate
  - UDP rate
  - ICMP rate
  - Source IP entropy
  - Average packet size
- Uses **threshold-based detection** as a fast first layer
- Sends suspicious traffic to the **Isolation Forest** for ML-based validation
- Automatically blocks confirmed malicious source IPs using **Linux iptables**

This layered architecture balances **detection speed and accuracy**: thresholds provide rapid detection of obvious volumetric attacks, while machine learning helps distinguish attacks from legitimate traffic spikes and more subtle anomalies.

### Technologies

- Python 3
- Scapy
- NumPy
- Scikit-learn
- Isolation Forest
- Linux / Ubuntu / Kali
- iptables
- Bash/Linux networking

### Key Features

- Real-time traffic monitoring
- Unsupervised anomaly detection
- No labeled dataset required
- Environment-adaptive baseline learning
- Automated IP blocking
- Modular detection and mitigation architecture
- Low computational overhead
- Protection against volumetric attacks such as **SYN, UDP, and ICMP floods**

The modular design also provides a foundation for future extensions such as **rate limiting, SDN integration, and advanced behavioral analysis**. fileciteturn2file0L174-L181
