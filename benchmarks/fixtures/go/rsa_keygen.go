// DET-GO-001: RSA key generation
package crypto

import (
	"crypto/rand"
	"crypto/rsa"
)

func GenerateRSAKey() (*rsa.PrivateKey, error) {
	privateKey, err := rsa.GenerateKey(rand.Reader, 2048)
	return privateKey, err
}
