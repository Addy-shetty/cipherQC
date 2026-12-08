// DET-JS-002: ECDH key generation
const crypto = require('crypto');

function performECDH() {
    const alice = crypto.createECDH('secp256k1');
    alice.generateKeys();

    const bob = crypto.createECDH('secp256k1');
    bob.generateKeys();

    const aliceSecret = alice.computeSecret(bob.getPublicKey());
    return aliceSecret;
}

module.exports = { performECDH };
