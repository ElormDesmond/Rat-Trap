package config

import (
	"encoding/json"
	"os"
)

type Bait struct {
	Path     string `json:"path"`
	Type     string `json:"type"`
	Severity string `json:"severity"`
}

type Config struct {
	Baits []Bait `json:"baits"`
}

func LoadConfig(path string) (*Config, error) {
	file, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer file.Close()

	var cfg Config
	decoder := json.NewDecoder(file)
	if err := decoder.Decode(&cfg); err != nil {
		return nil, err
	}

	return &cfg, nil
}
