"""
authorized_aes_encrypt_config_v2.py

用途：
    仅用于你对自己有授权的系统进行本地加密逻辑复现和调试。
    这个文件复现的是网页前端这一句：

        $("#saltPassword").val(
            encryptPassword($(LOGIN_PASSWORD_ID).val(), $("#pwdEncryptSalt").val())
        );

核心对应关系：
    PASSWORD          -> $(LOGIN_PASSWORD_ID).val()
    PWD_ENCRYPT_SALT  -> $("#pwdEncryptSalt").val()，实际作为 AES key 使用
    saltPassword      -> 最终提交给后端的加密密码字段

依赖：
    pip install pycryptodome

运行：
    python authorized_aes_encrypt_config_v2.py
"""


'''
标题：长江大学js逆向
用到的加密技术：标准 AES 对称加密算法，将密钥放在了返回的前端的一个组件里（#saltPassword）
步骤：1.先去F12--->network去搜索entrypt  去看看使用的什么加密方法  encryptPassword($(LOGIN_PASSWORD_ID).val(), $("#pwdEncryptSalt").val())
      2.然后去打断点，一步一步看调试，找到使用的什么方法，放到ai解析去
      3.结果发现两个随机生成的一个64位，一个16位的
      4.一个一个静态的密钥


'''


import base64
import secrets
from typing import Optional, Tuple

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


# =========================
# 配置区：你只需要改这里
# =========================

# 1. 明文密码：对应网页登录框里输入的密码
PASSWORD = "123"

# 2. pwdEncryptSalt：对应网页里的 $("#pwdEncryptSalt").val()
#    虽然变量名叫 Salt，但从你找到的调用关系看，它实际作为 AES_KEY 使用。
#    你可以在浏览器控制台执行：
#
#        $("#pwdEncryptSalt").val()
#
#    然后把返回值填到这里。
#
#    注意：它的 UTF-8 字节长度必须是 16、24 或 32，最常见是 16。
PWD_ENCRYPT_SALT = "0123456789abcdef"

# 3. 64 位随机前缀
#    保持 None：每次自动随机生成，符合网页真实逻辑。
#    如果你要和浏览器某一次结果完全对拍，就填浏览器断点抓到的 randomString(64)。
PREFIX = None
# PREFIX = "这里填浏览器断点抓到的64位随机前缀"

# 4. 16 位 IV
#    保持 None：每次自动随机生成，符合网页真实逻辑。
#    如果你要和浏览器某一次结果完全对拍，就填浏览器断点抓到的 randomString(16)。
IV = None
# IV = "这里填浏览器断点抓到的16位IV"


# =========================
# 下面一般不用改
# =========================

# 对应前端 JS：
# var $aes_chars = "ABCDEFGHJKMNPQRSTWXYZabcdefhijkmnprstwxyz2345678"
AES_CHARS = "ABCDEFGHJKMNPQRSTWXYZabcdefhijkmnprstwxyz2345678"


def random_string(n: int) -> str:
    """
    复现前端 randomString(n) 的字符集合。

    前端逻辑：
        function randomString(n) {
            var f = "";
            for (i = 0; i < n; i++)
                f += $aes_chars.charAt(Math.floor(Math.random() * aes_chars_len));
            return f
        }

    Python 这里使用 secrets.choice 生成随机字符。
    """
    return "".join(secrets.choice(AES_CHARS) for _ in range(n))


def to_cryptojs_utf8_bytes(text: str) -> bytes:
    """
    对应 CryptoJS.enc.Utf8.parse(text)。

    对普通 ASCII、数字、英文、中文字符串，直接 UTF-8 编码即可。
    """
    return text.encode("utf-8")


def check_aes_key(pwd_encrypt_salt: str) -> bytes:
    """
    检查并返回 AES key bytes。

    网页中：
        f = $("#pwdEncryptSalt").val()
        f = CryptoJS.enc.Utf8.parse(f)

    所以这里也先 strip，再 UTF-8 编码。
    """
    key_bytes = to_cryptojs_utf8_bytes(pwd_encrypt_salt.strip())

    if len(key_bytes) not in (16, 24, 32):
        raise ValueError(
            f"PWD_ENCRYPT_SALT 作为 AES key 使用时，UTF-8 字节长度必须是 16、24 或 32，"
            f"当前是 {len(key_bytes)}。\n"
            f"请检查浏览器控制台 $('#pwdEncryptSalt').val() 的真实返回值。"
        )

    return key_bytes


def check_iv(iv: str) -> bytes:
    """
    检查并返回 IV bytes。
    AES-CBC 的 IV 必须是 16 字节。
    """
    iv_bytes = to_cryptojs_utf8_bytes(iv)

    if len(iv_bytes) != 16:
        raise ValueError(
            f"IV 的 UTF-8 字节长度必须是 16，当前是 {len(iv_bytes)}。"
        )

    return iv_bytes


def get_aes_string(plaintext: str, pwd_encrypt_salt: str, iv: str) -> str:
    """
    复现前端 JS：

        function getAesString(n, f, c) {
            f = f.replace(/(^\\s+)|(\\s+$)/g, "");
            f = CryptoJS.enc.Utf8.parse(f);
            c = CryptoJS.enc.Utf8.parse(c);
            return CryptoJS.AES.encrypt(n, f, {
                iv: c,
                mode: CryptoJS.mode.CBC,
                padding: CryptoJS.pad.Pkcs7
            }).toString()
        }

    返回：
        Base64(ciphertext)
    """
    key_bytes = check_aes_key(pwd_encrypt_salt)
    iv_bytes = check_iv(iv)

    cipher = AES.new(key_bytes, AES.MODE_CBC, iv_bytes)
    ciphertext = cipher.encrypt(pad(to_cryptojs_utf8_bytes(plaintext), AES.block_size))

    # CryptoJS.AES.encrypt(...).toString() 在这里等价于 Base64(ciphertext)
    return base64.b64encode(ciphertext).decode("utf-8")


def encrypt_password(
    password: str,
    pwd_encrypt_salt: str,
    prefix: Optional[str] = None,
    iv: Optional[str] = None,
) -> Tuple[str, str, str]:
    """
    复现前端 JS：

        function encryptPassword(n, f) {
            return encryptAES(n, f)
        }

        function encryptAES(n, f) {
            return f ? getAesString(randomString(64) + n, f, randomString(16)) : n
        }

    参数：
        password:
            明文密码，对应 $(LOGIN_PASSWORD_ID).val()

        pwd_encrypt_salt:
            对应 $("#pwdEncryptSalt").val()
            在这里实际作为 AES key 使用。

        prefix:
            64 位随机前缀。
            None 表示自动随机生成。

        iv:
            16 位 IV。
            None 表示自动随机生成。

    返回：
        salt_password:
            最终写入 $("#saltPassword").val(...) 的密文

        used_prefix:
            本次使用的 64 位随机前缀

        used_iv:
            本次使用的 16 位 IV
    """
    if not pwd_encrypt_salt:
        # 对应前端 encryptAES(n, f) 里 f 为空时直接返回原文 n
        return password, "", ""

    used_prefix = prefix if prefix is not None else random_string(64)
    used_iv = iv if iv is not None else random_string(16)

    if len(used_prefix) != 64:
        raise ValueError(
            f"PREFIX 必须是 64 个字符，当前是 {len(used_prefix)} 个字符。"
        )

    if len(used_iv) != 16:
        raise ValueError(
            f"IV 必须是 16 个字符，当前是 {len(used_iv)} 个字符。"
        )

    plaintext = used_prefix + password
    salt_password = get_aes_string(
        plaintext=plaintext,
        pwd_encrypt_salt=pwd_encrypt_salt,
        iv=used_iv,
    )

    return salt_password, used_prefix, used_iv


def main() -> None:
    salt_password, used_prefix, used_iv = encrypt_password(
        password=PASSWORD,
        pwd_encrypt_salt=PWD_ENCRYPT_SALT,
        prefix=PREFIX,
        iv=IV,
    )

    print("========== 网页加密逻辑复现结果 ==========")
    print(f"PASSWORD / 登录框明文密码             : {PASSWORD}")
    print(f"PWD_ENCRYPT_SALT / $('#pwdEncryptSalt').val() : {PWD_ENCRYPT_SALT}")
    print(f"PREFIX / randomString(64)             : {used_prefix}")
    print(f"IV / randomString(16)                 : {used_iv}")
    print(f"saltPassword / $('#saltPassword').val(): {salt_password}")


if __name__ == "__main__":
    main()
