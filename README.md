# IoT Signal Reader

## Overview

IoT Signal Reader is a project designed to simulate, collect, process, and visualize signal data coming from IoT sensors. The system follows a modular architecture where sensor data is generated, processed, and displayed through a web-based dashboard.

This repository is intended for educational and architectural purposes, demonstrating how distributed components (such as simulators, processors, and dashboards) can work together in an IoT data pipeline.

## Features

* Sensor signal simulation
* Real-time data processing
* Dashboard visualization via web application
* Modular and container-friendly architecture
* Suitable for learning microservices and IoT data flow concepts

## Project Structure

```
Iot-signal-reader/
│
├── sensor-simulator/      # Simulates IoT signal data
├── data-processor/        # Processes incoming sensor data
├── dashboard/             # Frontend dashboard for visualization
├── Webapp.zip             # Web application archive (must be extracted)
├── docker-compose.yml     # Container orchestration (if included)
└── README.md
```

## Prerequisites

Before running the project, make sure you have the following installed:

* Docker (recommended)
* Docker Compose
* Python (if running services locally)
* Node.js (for the dashboard/web app if applicable)

## Important Setup Step

⚠️ **You must extract the `Webapp.zip` file before running the project.**

The web dashboard will not function correctly unless the contents of `Webapp.zip` are extracted into the appropriate directory (typically the dashboard or webapp folder).
After extraction, ensure the folder structure is preserved.

Example:

```
Unzip Webapp.zip → /dashboard (or the designated webapp directory)
```

## Installation & Setup

### Option 1: Using Docker (Recommended)

1. Clone the repository:

   ```bash
   git clone https://github.com/ecenadev/Iot-signal-reader.git
   cd Iot-signal-reader
   ```

2. Extract the web application:

   ```bash
   unzip Webapp.zip
   ```

3. Start the services:

   ```bash
   docker-compose up --build
   ```

4. Open the dashboard in your browser (usually):

   ```
   http://localhost:3000
   ```

   *(Port may vary depending on configuration)*

### Option 2: Manual Setup (Local Development)

1. Clone the repository:

   ```bash
   git clone https://github.com/ecenadev/Iot-signal-reader.git
   cd Iot-signal-reader
   ```

2. Extract the Webapp:

   ```bash
   unzip Webapp.zip
   ```

3. Start the sensor simulator:

   ```bash
   cd sensor-simulator
   python main.py
   ```

4. Start the data processor:

   ```bash
   cd ../data-processor
   python main.py
   ```

5. Run the dashboard/web application:

   ```bash
   cd ../dashboard
   npm install
   npm start
   ```

## How It Works

1. The sensor simulator generates IoT signal data (e.g., energy, environmental, or synthetic sensor values).
2. The data processor receives and processes the incoming signals.
3. Processed data is stored or forwarded to the dashboard.
4. The web dashboard visualizes the signals in real time for monitoring and analysis.

## Use Cases

* Academic IoT architecture demonstrations
* Microservices and distributed systems learning
* Signal monitoring system prototypes
* Energy or sensor data visualization projects

## Troubleshooting

* If the dashboard does not load, verify that **Webapp.zip has been extracted correctly**.
* Ensure all required services are running.
* Check port conflicts if the web interface is not accessible.
* Review container logs (if using Docker):

  ```bash
  docker-compose logs
  ```

## Contributing

Contributions are welcome. You can:

* Improve documentation
* Add new sensor simulation features
* Enhance visualization components
* Optimize data processing logic

## License

This project is intended for educational and research purposes. Please check the repository for license details before commercial use.
