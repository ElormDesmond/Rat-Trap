package main

import (
	"flag"
	"log"
	"os"
	"rat-trap/core/config"
	"rat-trap/core/server"
)

func main() {
	configPath := flag.String("config", "../orchestrator/data/active_baits.json", "Path to the bait configuration file")
	port := flag.Int("port", 8080, "Port to listen on")
	logFile := flag.String("log", "../logs/tarpit_access.log", "Path to the log file")
	flag.Parse()

	// Set up logging to file
	f, err := os.OpenFile(*logFile, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0644)
	if err != nil {
		log.Fatalf("error opening log file: %v", err)
	}
	defer f.Close()
	log.SetOutput(f)

	// Also log to stdout for visibility
	log.SetOutput(os.Stdout)

	cfg, err := config.LoadConfig(*configPath)
	if err != nil {
		log.Fatalf("Error loading config: %v", err)
	}

	var paths []string
	for _, b := range cfg.Baits {
		paths = append(paths, b.Path)
	}

	server.StartTarpit(*port, paths)
}
