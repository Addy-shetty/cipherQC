// DET-GO-004: ML-KEM (PQC - no finding expected, Go 1.24+)
package crypto

import (
	"crypto/mlkem"
)

func GenerateMLKEMKey() (*mlkem.PrivateKey, error) {
	// Go 1.24+ ML-KEM support - quantum safe
	privateKey, err := mlkem.GenerateKey768()
	return privateKey, err
}
