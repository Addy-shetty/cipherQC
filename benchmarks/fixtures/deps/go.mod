// DET-DEPS-003: Go module with old Go version (no crypto/mlkem)
module example.com/crypto-service

go 1.22

require (
    golang.org/x/crypto v0.21.0
)
