# Rat-Trap Adaptive Tarpit Honeypot

## Description
Rat-Trap is a proactive security tool designed to neutralize automated mass-scanning activities. It functions as a deceptive honeypot that identifies malicious probes and holds the connection open indefinitely. By drip-feeding tiny amounts of data to the scanner the system exhausts the attacker resources and stalls their scanning tools.

## Scope
The scope of this project is to provide a low-resource active defense mechanism against broad-spectrum scanning. It is specifically optimized to target bots and automated scripts rather than human users.

## Framework
The project uses a hybrid architecture for maximum efficiency. The core connection-handling engine is written in Go to leverage high-concurrency goroutines. The orchestration and monitoring layer is written in Python to handle dynamic configuration and log analysis.

## Combatting Threats
Rat-Trap is specifically built to combat mass-scanning toolsets such as the Ratman suite and other Brazilian hacktivist TTPs. It targets common automated dorks including Magento e-commerce vulnerabilities, WordPress login probes, and cPanel administrative ports.

## Where to Use
This system should be deployed at the network edge on a Linux server. It is best used behind a reverse proxy like Nginx or Traefik where specific malicious paths can be redirected into the tarpit while legitimate traffic remains unaffected.

## Implementation Details
The system consists of a Go backend that manages the TCP-level stalling and a Python frontend that manages the bait paths. Logs are generated in real-time to provide technical intelligence on the origin and nature of the attacks.

## How to Test
Testing can be performed by running the server locally and using a multi-threaded tool like curl to attempt access on a bait path. The observer will show the connection being established and the drip-feed behavior will cause the client to hang until the session times out.

## How to Run
Navigate to the orchestrator directory and execute the main Python script. This will initialize the Go server on the specified port. Use the provided Makefile for automated setup and build commands.
