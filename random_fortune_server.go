package main

import (
	"fmt"
	"log"
	"math/rand"
	"net/http"
	"time"
)

var fortunes = []string{
	"Today is a great day to write Go.",
	"A small bug avoided is a big win.",
	"Refactor first, optimize later.",
	"Your next build will be green.",
}

func init() {
	rand.Seed(time.Now().UnixNano())
}

func fortuneHandler(w http.ResponseWriter, r *http.Request) {
	if len(fortunes) == 0 {
		http.Error(w, "no fortunes available", http.StatusInternalServerError)
		return
	}
	f := fortunes[rand.Intn(len(fortunes))]
	w.Header().Set("Content-Type", "text/plain; charset=utf-8")
	w.Header().Set("Cache-Control", "public, max-age=30")
	fmt.Fprintln(w, f)
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("/fortune", fortuneHandler)

	srv := &http.Server{
		Addr:         ":8080",
		Handler:      mux,
		ReadTimeout:  5 * time.Second,
		WriteTimeout: 10 * time.Second,
		IdleTimeout:  120 * time.Second,
	}

	log.Println("starting fortune server on :8080")
	if err := srv.ListenAndServe(); err != nil && err != http.ErrServerClosed {
		log.Fatalf("server failed: %v", err)
	}
}
