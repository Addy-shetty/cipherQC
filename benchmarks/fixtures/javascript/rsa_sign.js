// DET-JS-003: RSA signature
const crypto = require('crypto');

function signWithRSA(data, privateKey) {
    const sign = crypto.createSign('RSA-SHA256');
    sign.update(data);
    return sign.sign(privateKey, 'hex');
}

module.exports = { signWithRSA };
