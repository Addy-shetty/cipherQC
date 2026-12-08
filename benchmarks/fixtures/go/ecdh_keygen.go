// DET-GO-003: ECDH P-256 key generation
package crypto

import (
	"crypto/ecdh"
	"crypto/rand"
)

func GenerateECDHKey() (*ecdh.PrivateKey, error) {
	privateKey, err := ecdh.P256().GenerateKey(rand.Reader)
	return privateKey, err
}
