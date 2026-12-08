// DET-JS-008: JWT RS256 with jsonwebtoken library
const jwt = require('jsonwebtoken');

function signJWT(payload, privateKey) {
    const token = jwt.sign(payload, privateKey, { algorithm: 'RS256' });
    return token;
}

module.exports = { signJWT };
