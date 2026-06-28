
l1="rltfin41xhvwjgyd75s8aq2oebm0369u"

function o(t, e) {
            var n = (65535 & t) + (65535 & e);
            return (t >> 16) + (e >> 16) + (n >> 16) << 16 | 65535 & n
        }
        function l(q, a, b, t, s, e) {
            return o((n = o(o(a, q), o(t, e))) << (r = s) | n >>> 32 - r, b);
            var n, r
        }
        function c(a, b, t, e, n, s, r) {
            return l(b & t | ~b & e, a, b, n, s, r)
        }
        function d(a, b, t, e, n, s, r) {
            return l(b & e | t & ~e, a, b, n, s, r)
        }
        function f(a, b, t, e, n, s, r) {
            return l(b ^ t ^ e, a, b, n, s, r)
        }
        function h(a, b, t, e, n, s, r) {
            return l(t ^ (b | ~e), a, b, n, s, r)
        }
        function m(t, e) {
            var i, n, r, l, m;
            t[e >> 5] |= 128 << e % 32,
            t[14 + (e + 64 >>> 9 << 4)] = e;
            var a = 1732584193
              , b = -271733879
              , v = -1732584194
              , y = 271733878;
            for (i = 0; i < t.length; i += 16)
                n = a,
                r = b,
                l = v,
                m = y,
                a = c(a, b, v, y, t[i], 7, -680876936),
                y = c(y, a, b, v, t[i + 1], 12, -389564586),
                v = c(v, y, a, b, t[i + 2], 17, 606105819),
                b = c(b, v, y, a, t[i + 3], 22, -1044525330),
                a = c(a, b, v, y, t[i + 4], 7, -176418897),
                y = c(y, a, b, v, t[i + 5], 12, 1200080426),
                v = c(v, y, a, b, t[i + 6], 17, -1473231341),
                b = c(b, v, y, a, t[i + 7], 22, -45705983),
                a = c(a, b, v, y, t[i + 8], 7, 1770035416),
                y = c(y, a, b, v, t[i + 9], 12, -1958414417),
                v = c(v, y, a, b, t[i + 10], 17, -42063),
                b = c(b, v, y, a, t[i + 11], 22, -1990404162),
                a = c(a, b, v, y, t[i + 12], 7, 1804603682),
                y = c(y, a, b, v, t[i + 13], 12, -40341101),
                v = c(v, y, a, b, t[i + 14], 17, -1502002290),
                a = d(a, b = c(b, v, y, a, t[i + 15], 22, 1236535329), v, y, t[i + 1], 5, -165796510),
                y = d(y, a, b, v, t[i + 6], 9, -1069501632),
                v = d(v, y, a, b, t[i + 11], 14, 643717713),
                b = d(b, v, y, a, t[i], 20, -373897302),
                a = d(a, b, v, y, t[i + 5], 5, -701558691),
                y = d(y, a, b, v, t[i + 10], 9, 38016083),
                v = d(v, y, a, b, t[i + 15], 14, -660478335),
                b = d(b, v, y, a, t[i + 4], 20, -405537848),
                a = d(a, b, v, y, t[i + 9], 5, 568446438),
                y = d(y, a, b, v, t[i + 14], 9, -1019803690),
                v = d(v, y, a, b, t[i + 3], 14, -187363961),
                b = d(b, v, y, a, t[i + 8], 20, 1163531501),
                a = d(a, b, v, y, t[i + 13], 5, -1444681467),
                y = d(y, a, b, v, t[i + 2], 9, -51403784),
                v = d(v, y, a, b, t[i + 7], 14, 1735328473),
                a = f(a, b = d(b, v, y, a, t[i + 12], 20, -1926607734), v, y, t[i + 5], 4, -378558),
                y = f(y, a, b, v, t[i + 8], 11, -2022574463),
                v = f(v, y, a, b, t[i + 11], 16, 1839030562),
                b = f(b, v, y, a, t[i + 14], 23, -35309556),
                a = f(a, b, v, y, t[i + 1], 4, -1530992060),
                y = f(y, a, b, v, t[i + 4], 11, 1272893353),
                v = f(v, y, a, b, t[i + 7], 16, -155497632),
                b = f(b, v, y, a, t[i + 10], 23, -1094730640),
                a = f(a, b, v, y, t[i + 13], 4, 681279174),
                y = f(y, a, b, v, t[i], 11, -358537222),
                v = f(v, y, a, b, t[i + 3], 16, -722521979),
                b = f(b, v, y, a, t[i + 6], 23, 76029189),
                a = f(a, b, v, y, t[i + 9], 4, -640364487),
                y = f(y, a, b, v, t[i + 12], 11, -421815835),
                v = f(v, y, a, b, t[i + 15], 16, 530742520),
                a = h(a, b = f(b, v, y, a, t[i + 2], 23, -995338651), v, y, t[i], 6, -198630844),
                y = h(y, a, b, v, t[i + 7], 10, 1126891415),
                v = h(v, y, a, b, t[i + 14], 15, -1416354905),
                b = h(b, v, y, a, t[i + 5], 21, -57434055),
                a = h(a, b, v, y, t[i + 12], 6, 1700485571),
                y = h(y, a, b, v, t[i + 3], 10, -1894986606),
                v = h(v, y, a, b, t[i + 10], 15, -1051523),
                b = h(b, v, y, a, t[i + 1], 21, -2054922799),
                a = h(a, b, v, y, t[i + 8], 6, 1873313359),
                y = h(y, a, b, v, t[i + 15], 10, -30611744),
                v = h(v, y, a, b, t[i + 6], 15, -1560198380),
                b = h(b, v, y, a, t[i + 13], 21, 1309151649),
                a = h(a, b, v, y, t[i + 4], 6, -145523070),
                y = h(y, a, b, v, t[i + 11], 10, -1120210379),
                v = h(v, y, a, b, t[i + 2], 15, 718787259),
                b = h(b, v, y, a, t[i + 9], 21, -343485551),
                a = o(a, n),
                b = o(b, r),
                v = o(v, l),
                y = o(y, m);
            return [a, b, v, y]
        }
        function v(input) {
            var i, output = "", t = 32 * input.length;
            for (i = 0; i < t; i += 8)
                output += String.fromCharCode(input[i >> 5] >>> i % 32 & 255);
            return output
        }
        function y(input) {
            var i, output = [];
            for (output[(input.length >> 2) - 1] = void 0,
            i = 0; i < output.length; i += 1)
                output[i] = 0;
            var t = 8 * input.length;
            for (i = 0; i < t; i += 8)
                output[i >> 5] |= (255 & input.charCodeAt(i / 8)) << i % 32;
            return output
        }
        function w(input) {
            var t, i, e = "0123456789abcdef", output = "";
            for (i = 0; i < input.length; i += 1)
                t = input.charCodeAt(i),
                output += e.charAt(t >>> 4 & 15) + e.charAt(15 & t);
            return output
        }
        function x(input) {
            return unescape(encodeURIComponent(input))
        }
        function _(s) {
            return function(s) {
                return v(m(y(s), 8 * s.length))
            }(x(s))
        }
        function C(t, e) {
            return function(t, data) {
                var i, e, n = y(t), r = [], o = [];
                for (r[15] = o[15] = void 0,
                n.length > 16 && (n = m(n, 8 * t.length)),
                i = 0; i < 16; i += 1)
                    r[i] = 909522486 ^ n[i],
                    o[i] = 1549556828 ^ n[i];
                return e = m(r.concat(y(data)), 512 + 8 * data.length),
                v(m(o.concat(e), 640))
            }(x(t), x(e))
        }
        function Q(t, e, n) {
            return e ? n ? C(e, t) : w(C(e, t)) : n ? _(t) : w(_(t))
        }
        
function get_sign(n){
    result = Q(n.join("") + l1)
    return result
}

    


//解密部分算是完成了