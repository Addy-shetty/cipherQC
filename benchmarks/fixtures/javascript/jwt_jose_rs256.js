// DET-JS-006: JWT RS256 with jose library
import * as jose from 'jose';

async function signJWT(payload, privateKey) {
    const jwt = await new jose.SignJWT(payload)
        .setProtectedHeader({ alg: 'RS256' })
        .sign(privateKey);
    return jwt;
}

export { signJWT };
