// DET-JS-004: MD5 hash (classically weak)
const crypto = require('crypto');

function hashWithMD5(data) {
    const hash = crypto.createHash('md5');
    hash.update(data);
    return hash.digest('hex');
}

module.exports = { hashWithMD5 };
