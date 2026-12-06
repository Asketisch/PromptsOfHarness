<!--
source_module: "/$bunfs/root/chunk-366kcdb8.js"
ccVersion: "2.1.337"
-->
((weights, framed) => {
      'use strict';
      const R = { __proto__: null };
      for (const k of Object.getOwnPropertyNames(Reflect)) R[k] = Reflect[k];
      const { apply, construct, defineProperty } = R;
      const builtinBind = Function.prototype.bind;
      const BuiltinProxy = Proxy;
      const _RangeError = RangeError, _TypeError = TypeError;
      const { get, set } = WeakMap.prototype;
      const _Set = Set, { has, add } = Set.prototype, { trunc } = Math;
      const weigh = (target, added) => {
        if (weights === undefined) return 0;
        const weight = (apply(get, weights, [target]) ?? 0) + added;
        if (weight > 4096) throw new _RangeError('This value is bound or wrapped too much. Use a plain function, or wrap the original value.');
        return weight;
      };
      const keep = (made, weight) => { if (weights !== undefined) apply(set, weights, [made, weight]); return made };
      const isObject = v => (typeof v === 'object' && v !== null) || typeof v === 'function';
      const forward = {
        __proto__: null,
        get: (t, k, r) => R.get(t, k, r),
        set: (t, k, v, r) => R.set(t, k, v, r),
        has: (t, k) => R.has(t, k),
        apply: (t, self, a) => { const result = apply(t, self, a); return result },
        construct: (t, a, made) => { const result = construct(t, a, made); return result },
      };
      const copies = {
        __proto__: null,
        construct: made => {
          if (!isObject(made)) throw new _TypeError("Result from Proxy handler's 'construct' method should be an object");
          return made;
        },
        ownKeys: keys => {
          if (!isObject(keys)) return keys;
          const copy = [], seen = new _Set();
          for (let i = 0, n = trunc(keys.length); i < n; i++) {
            const key = copy[i] = keys[i];
            if ((typeof key !== 'string' && typeof key !== 'symbol') || apply(has, seen, [key])) break;
            apply(add, seen, [key]);
          }
          return copy;
        },
        getOwnPropertyDescriptor: found => {
          if (!isObject(found)) return found;
          const copy = { __proto__: null };
          for (const k of ['enumerable', 'configurable', 'value', 'writable', 'get', 'set']) {
            if (k in found) copy[k] = found[k];
          }
          return copy;
        },
      };
      const traps = { __proto__: null };
      for (const k in R) {
        const plain = copies[k] ?? (result => result);
        defineProperty(traps, k, { __proto__: null, get() {
          const { handler } = this;
          if (handler === null) throw new _TypeError('Proxy has already been revoked. No more operations are allowed to be performed on it');
          const trap = handler[k];
          if (trap === undefined || trap === null) return forward[k];
          if (typeof trap !== 'function') throw new _TypeError("'" + k + "' property of a Proxy's handler should be callable");
          return function standInTrap(...a) { return plain(apply(trap, handler, a)) };
        } });
      }
      const everyTrap = handler => isObject(handler) ? { __proto__: traps, handler } : handler;
      for (const spreads of [Function.prototype.apply, Function.prototype.call, apply, construct]) {
        const { [spreads.name]: frame } = {
          [spreads.name](...a) { const result = apply(spreads, this, a); return result },
        };
        defineProperty(frame, 'length', { __proto__: null, value: spreads.length });
        apply(set, framed, [spreads, frame]);
      }
      const standIns = {
        bind(self, ...args) {
          const weight = weigh(this, 4 + args.length);
          return keep(apply(builtinBind, apply(get, framed, [this]) ?? this, arguments), weight);
        },
        revocable(target, handler) {
          const weight = weigh(target, 64);
          const standing = everyTrap(handler);
          const made = keep(construct(BuiltinProxy, [target, standing]), weight);
          return { proxy: made, revoke: (0, () => { standing.handler = null }) };
        },
      };
      const StandIn = class Proxy extends null {
        constructor(target, handler) {
          const weight = weigh(target, 64);
          return keep(construct(BuiltinProxy, [target, everyTrap(handler)]), weight);
        }
        static [Symbol.hasInstance](value) {
          if (isObject(value)) throw new _TypeError('instanceof called on an object with an invalid prototype property.');
          return false;
        }
      };
      const proxy = apply(builtinBind, StandIn, []);
      const hidden = value => ({ __proto__: null, value, writable: true, enumerable: false, configurable: true });
      defineProperty(proxy, 'name', { __proto__: null, value: 'Proxy' });
      defineProperty(proxy, 'revocable', hidden(standIns.revocable));
      delete globalThis.Proxy;
      if ('Proxy' in globalThis) throw new _TypeError('Proxy could not be replaced');
      defineProperty(globalThis, 'Proxy', hidden(proxy));
      defineProperty(Function.prototype, 'bind', hidden(standIns.bind));
    })
