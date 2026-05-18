package server

import (
	"fmt"
	"log"
	"math/rand"
	"net/http"
	"time"
)

func TarpitHandler(w http.ResponseWriter, r *http.Request) {
	ip := r.RemoteAddr
	path := r.URL.Path
	ua := r.UserAgent()

	log.Printf("[!] TRAPPED: IP=%s Path=%s UA=%s\n", ip, path, ua)

	// Set headers to prevent caching and keep connection alive
	w.Header().Set("Content-Type", "text/plain")
	w.Header().Set("X-Content-Type-Options", "nosniff")
	w.Header().Set("Cache-Control", "no-cache, no-store, must-revalidate")

	// Infinite loop to drip data
	for {
		// Drip 1 byte of garbage data
		garbage := []byte{byte(rand.Intn(256))}
		_, err := w.Write(garbage)
		if err != nil {
			log.Printf("[-] Connection closed by %s\n", ip)
			return
		}

		// Flush the response to ensure it's sent to the client
		if flusher, ok := w.(http.Flusher); ok {
			flusher.Flush()
		}

		// Sleep for a random interval between 10 and 15 seconds
		sleepDuration := time.Duration(10+rand.Intn(6)) * time.Second
		time.Sleep(sleepDuration)
	}
}

func StartTarpit(port int, paths []string) {
	mux := http.NewServeMux()

	for _, path := range paths {
		mux.HandleFunc(path, TarpitHandler)
		log.Printf("[*] Bait set at: %s\n", path)
	}

	// Default handler for non-bait paths (optional: can also tarpit everything)
	mux.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		http.NotFound(w, r)
	})

	server := &http.Server{
		Addr:    fmt.Sprintf(":%d", port),
		Handler: mux,
	}

	log.Printf("[*] Rat-Trap Tarpit listening on port %d...\n", port)
	if err := server.ListenAndServe(); err != nil {
		log.Fatal(err)
	}
}
