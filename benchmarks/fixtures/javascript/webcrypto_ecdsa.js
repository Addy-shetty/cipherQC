// DET-JS-005: WebCrypto ECDSA
async function generateECDSAKey() {
    const keyPair = await crypto.subtle.generateKey(
        {
            name: 'ECDSA',
            namedCurve: 'P-256'
        },
        true,
        ['sign', 'verify']
    );
    return keyPair;
}

module.exports = { generateECDSAKey };
