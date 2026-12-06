<!--
source_module: "/$bunfs/root/chunk-jys6kp1p.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "e_"
  - var_1: "e_"
  - var_2: "kdt"
  - var_3: "_Cn"
  - var_4: "X0r"
  - var_5: "kdt"
  - var_6: "_Cn"
  - var_7: "tHr"
  - var_8: "kdt"
  - var_9: "_Cn"
  - var_10: "DZn"
  - var_11: "kdt"
  - var_12: "kdt"
  - var_13: "e_"
  - var_14: "e_"
  - var_15: "e_"
  - var_16: "e_"
-->
(() => {
      // Capture intrinsics in closure NOW (literal-eval time, pre-user-code).
      // Global identifiers inside these function bodies resolve at CALL time
      // via globalThis — hardenVMIntrinsics freezes the String/Object
      // constructor OBJECTS but the globalThis bindings stay writable, so VM
      // code can reassign globalThis.String and a call-time lookup would use
      // it (same convention as createVMClone in vmHardening.ts). The
      // value-captured members below (Err/errorNames) are immune by
      // construction, and stringify and toStr call what is captured here.
      const _String = String, _keys = Object.keys,
            _defineProperty = Object.defineProperty, _isArray = Array.isArray,
            _Error = Error, _TypeError = TypeError, _parse = JSON.parse,
            _stringify = JSON.stringify, _apply = Reflect.apply,
            _Promise = Promise
      // Intrinsics for the rebuild* builders, captured for the same reason. The
      // builders read a source through these, a typed-array index or a descriptor:
      // never a named or symbol property by Get, its prototype or its iterator.
      const _Map = Map, _Set = Set, _RegExp = RegExp, _DataView = DataView,
            _ArrayBuffer = ArrayBuffer, _Uint8Array = Uint8Array, _Date = Date,
            _WeakMap = WeakMap, _WeakSet = WeakSet,
            _AggregateError = AggregateError, _isView = ArrayBuffer.isView,
            _min = Math.min, _gOPD = Object.getOwnPropertyDescriptor,
            _getProto = Object.getPrototypeOf, _ownKeys = Reflect.ownKeys
      const _getter = (proto, key) => _gOPD(proto, key).get
      const _TypedArrayProto = _getProto(Int8Array.prototype)
      // The length getter gives 0 for a detached or out-of-bounds view.
      const _taName = _getter(_TypedArrayProto, Symbol.toStringTag),
            _taLength = _getter(_TypedArrayProto, 'length')
      const _taCtors = { __proto__: null,
        Int8Array, Uint8Array, Uint8ClampedArray, Int16Array, Uint16Array,
        Int32Array, Uint32Array, Float32Array, Float64Array,
        BigInt64Array, BigUint64Array,
        ...(typeof Float16Array !== 'undefined' ? { Float16Array } : {}),
      }
      const _dvBuffer = _getter(DataView.prototype, 'buffer'),
            _dvByteOffset = _getter(DataView.prototype, 'byteOffset'),
            _dvByteLength = _getter(DataView.prototype, 'byteLength'),
            _abByteLength = _getter(ArrayBuffer.prototype, 'byteLength'),
            _dateGetTime = Date.prototype.getTime
      const _mapEntries = Map.prototype.entries,
            _mapSize = _getter(Map.prototype, 'size'),
            _mapIterNext = _getProto(new Map().entries()).next,
            _setValues = Set.prototype.values,
            _setSize = _getter(Set.prototype, 'size'),
            _setIterNext = _getProto(new Set().values()).next
      // Every built-in Error class this engine has, the same list the
      // intrinsics are frozen from (vmHardening.ts).
      const _SuppressedError = globalThis.SuppressedError
      const _errorClasses = [
        Error, EvalError, RangeError, ReferenceError, SyntaxError, TypeError,
        URIError, AggregateError, _SuppressedError,
      ].filter(C => typeof C === 'function')
      const _errorCtors = { __proto__: null }
      for (const C of _errorClasses) _errorCtors[C.name] = C
      // A copy that stopped at MAX_VM_ARRAY_LENGTH says so where the model
      // will read it: its true size, as an own property inspect prints.
      const _markTruncated = (out, size) => {
        if (size > ${var_0}) {
          _defineProperty(out, 'truncatedFrom', { value: size, writable: true, enumerable: true, configurable: true })
        }
        return out
      }
      // RegExp.prototype.flags reads each flag by a property Get on the
      // instance, which an own accessor would intercept; the per-flag getters
      // read the slot. A flag this engine lacks is skipped.
      const _reSource = _getter(RegExp.prototype, 'source')
      const _reFlags = [
        ['d', 'hasIndices'], ['g', 'global'], ['i', 'ignoreCase'],
        ['m', 'multiline'], ['s', 'dotAll'], ['u', 'unicode'],
        ['v', 'unicodeSets'], ['y', 'sticky'],
      ].map(([ch, name]) => [ch, _gOPD(RegExp.prototype, name)?.get])
       .filter(([, get]) => get !== undefined)
      // At most MAX_VM_ARRAY_LENGTH results: a longer walk is host work the vm
      // timeout cannot interrupt.
      const _drain = (it, next) => {
        const out = []
        while (out.length < ${var_1}) {
          const r = _apply(next, it, [])
          if (r.done) break
          out[out.length] = r.value
        }
        return out
      }
      const _errorProtos = new _Set(_errorClasses.map(C => C.prototype)), _setHas = Set.prototype.has
      const _isError = Error.isError ?? (() => false)
      // A read of one of these builds an Error's stack.
      const _stackKeys = { __proto__: null, line: 0, column: 0, originalLine: 0, originalColumn: 0, sourceURL: 0, stack: 0 }
      // Whether a read of o.name or o.message runs no getter or trap, and gives no object.
      const _readsQuietly = (o, key, hasTraps) => {
        for (let hops = 0; hops < 64; hops++) {
          if (o === null || _apply(_setHas, _errorProtos, [o])) return true
          if (hasTraps(o)) return false
          const d = _gOPD(o, key)
          if (d !== undefined) return 'value' in d && (d.value === null || (typeof d.value !== 'object' && typeof d.value !== 'function'))
          o = _getProto(o)
        }
        return false
      }
      // The error-message extractor for every catch in this literal but resolveDeep's
      // (also exported as errMsg). Read .message ONCE — a stateful accessor
      // can return a string to a typeof check and a hostile VM value to a
      // re-read, smuggling a non-string into {error} objects that cross to
      // the host. String() fallback via the captured intrinsic; never
      // throws ('<unprintable thrown value>' for poison getters), so a
      // throwing getter can't turn an {error} return into a raw rejection.
      const _errStr = (e) => {
        try {
          const m = e?.message
          return typeof m === 'string' ? m : _String(e)
        } catch {
          return '<unprintable thrown value>'
        }
      }
      // .stack under the same rules (exported as errStack): one read, a
      // string or nothing, never throws. A primitive, such as the string that refuses a script at its start,
      // has no stack. A read could only find what a script put on a prototype, a getter included.
      const _errStack = (e) => {
        try {
          const s = typeof e === 'object' || typeof e === 'function' ? e?.stack : ''
          return typeof s === 'string' ? s : ''
        } catch {
          return ''
        }
      }
      // MCP inner-call failures cross the realm boundary by NAME: the
      // host-side wrapper throws an error named MCP_INNER_TOOL_ERROR_NAME
      // (toolWrappers.ts, flag-gated), and this rebuilds it as a VM-realm
      // Error so the script's catch never holds a host-realm object (a host
      // Error would be a sandbox escape via e.constructor.constructor). Each
      // property is read ONCE and typeof-gated (stateful-accessor hygiene,
      // same as _errStr); only string primitives cross, and .detail is
      // re-parsed from JSON with VM-realm _parse so the object is VM-owned.
      const _throwMcpVM = (e) => {
        const err = new _Error(_errStr(e))
        _defineProperty(err, 'name', { value: '${var_2}', configurable: true, writable: true })
        const t = e?.toolName
        if (typeof t === 'string') {
          _defineProperty(err, 'toolName', { value: t, enumerable: true, configurable: true, writable: true })
        }
        const m = e?.error
        _defineProperty(err, 'error', { value: typeof m === 'string' ? m : _errStr(e), enumerable: true, configurable: true, writable: true })
        const d = e?.detailJson
        if (typeof d === 'string') {
          try {
            _defineProperty(err, 'detail', { value: _parse(d), enumerable: true, configurable: true, writable: true })
          } catch {}
          // Also stamp detailJson (non-enumerable plumbing) so the rebuilt
          // error round-trips through a SECOND _throwMcpVM: a helper whose
          // tool is an MCP tool (an SDK MCP server may register one under a
          // bare name such as Read) re-enters wrap()'s catch with the
          // rebuilt error (rejections propagate by identity), and without
          // this the second pass reads e?.detailJson === undefined and
          // silently drops .detail, breaking the advertised e.detail
          // contract on the nested path.
          try {
            _defineProperty(err, 'detailJson', { value: d, enumerable: false, configurable: true, writable: true })
          } catch {}
        }
        throw err
      }
      // ScriptOverError crosses by name too, with its message only.
      const _throwScriptOverVM = (e) => {
        const err = new _Error(_errStr(e))
        _defineProperty(err, 'name', { value: '${var_3}', configurable: true, writable: true })
        throw err
      }
      // A VM promise that settles with what call() returns. VM code never awaits
      // a host promise: on engines with the bug, the next thenable awaited after
      // one gets a host-realm resolving function. Promise.resolve does not help.
      // The call runs in the executor so a stack overflow on entry comes before
      // any host work. A throw and a rejection reach wrap's catch as before.
      const _viaVM = (call) => new _Promise((resolve, reject) => {
        const returned = call()
        const then = returned !== null && typeof returned === 'object' ? returned.then : undefined
        if (typeof then === 'function') _apply(then, returned, [resolve, reject])
        else resolve(returned)
      })
      return {
      arr: () => [],
      obj: () => ({}),
      parseJson: (text) => _parse(text),
      guardLists: ${var_4},
      // toString gives the JSON back, so that JSON.parse(value) works as it did
      // on the text. A member named toString stays the data it is.
      parseJsonPrintedAsJson: (text) => {
        const value = _parse(text)
        if (value !== null && typeof value === 'object' && _gOPD(value, 'toString') === undefined) {
          _defineProperty(value, 'toString', {
            value: function toString() {
              'use strict'
              try { const str = _stringify(value); return str } catch { return '[object Object]' }
            },
            writable: true,
            configurable: true,
            enumerable: false,
          })
        }
        return value
      },
      stringifyShowing: (v, shown) => {
        'use strict'
        const str = _stringify(v, (_key, member) => { const text = shown(member); return text ?? member }, 2)
        return str
      },
      wrap: (hostFn, cloneFn, sanitizeFn) => (...args) => {
        // tool() means tool({}), as for a direct call. An explicit undefined is passed on,
        // and the tool's schema refuses it: it is usually a value the script failed to set.
        const input = args.length === 0 ? {} : args[0]
        const p = (async () => {
          // INTAKE sanitize, VM-side (🛡️ HIGH, §10.5.12): hostFn's input is
          // otherwise a live VM reference whose get/ownKeys traps would
          // receive HOST-realm argArrays when host code (zod parse, the
          // consent param walk) reads it on V8. The walk runs here in the
          // VM, so traps only ever see VM-realm arguments; hostFn receives
          // inert data-property containers, or text (toolInputOf).
          try { return cloneFn(await _viaVM(() => hostFn(sanitizeFn ? sanitizeFn(input) : input))) }
          catch (e) {
            // Read .name ONCE (stateful-accessor hygiene, as _errStr).
            const n = e?.name
            if (n === '${var_5}') _throwMcpVM(e)
            if (n === '${var_6}') _throwScriptOverVM(e)
            // A call refused for its arguments (unwritableArguments.ts) also
            // crosses by name. Only the message, a string, goes into the
            // VM-realm error that the script catches.
            if (n === '${var_7}') throw new _TypeError(_errStr(e))
            return { error: _errStr(e) }
          }
        })()
        // With the stack nearly full, p.catch() can itself overflow. p must
        // still be returned, or nothing can handle its rejection. The catch {}
        // stays empty: even reading the error there can overflow again.
        try { p.catch(() => {}) } catch {}
        return p
      },
      wrapN: (hostFn, cloneFn, sanitizeFn) => (...args) => {
        const p = (async () => {
          // Same intake sanitize as wrap, per positional arg.
          try { return cloneFn(await _viaVM(() => hostFn(...(sanitizeFn ? args.map(a => sanitizeFn(a)) : args)))) }
          catch (e) {
            // Read .name ONCE (stateful-accessor hygiene, as _errStr).
            const n = e?.name
            if (n === '${var_8}') _throwMcpVM(e)
            if (n === '${var_9}') _throwScriptOverVM(e)
            return { error: _errStr(e) }
          }
        })()
        try { p.catch(() => {}) } catch {}
        return p
      },
      resolveDeep: async (v, cloneFn, hasTraps) => {
        // Nothing here runs a script's code (a getter, a trap, a then() of its own), and it never rejects.
        const quiet = (o) => o !== null && (typeof o === 'object' || typeof o === 'function') && !hasTraps(o)
        const own = (o, k) => { const d = quiet(o) ? _gOPD(o, k) : undefined; return d !== undefined && 'value' in d ? d.value : undefined }
        // Whether an await of it runs none.
        const isPlainPromise = (o) => quiet(o) && _getProto(o) === _Promise.prototype &&
          _gOPD(o, 'then') === undefined && _gOPD(o, 'constructor') === undefined
        // The message text, or a $ result's. Else the thrown object, which must then go through cloneFn, if its message is
        // its own data or can be read with no script code. Other objects and functions get fixed words.
        const errorOf = (e) => {
          const reads = quiet(e) && _readsQuietly(e, 'message', hasTraps)
          const m = reads ? e.message : own(e, 'message')
          if (typeof m === 'string') return m
          const output = own(e, '${var_10}')
          const code = own(e, 'exitCode')
          if (typeof output === 'string' && typeof own(e, 'stdout') === 'string' && (typeof code === 'number' || code === null)) return output
          if (typeof e === 'object' && (reads || m !== undefined)) return e
          return e !== null && (typeof e === 'object' || typeof e === 'function') ? '<unprintable thrown value>' : _String(e)
        }
        // SECURITY: scripts read a failure's error as text, so only a copy for the host gets a thrown object.
        const wordsOf = (e) => { const error = errorOf(e); return typeof error === 'string' ? error : '<unprintable thrown value>' }
        const copiedErrorOf = (e) => { try { return cloneFn(errorOf(e)) } catch { return '<unprintable thrown value>' } }
        // This catch's {error} value does not go through cloneFn as a whole,
        // so each member MUST be a primitive or cloneFn's copy, keeping raw
        // VM objects from crossing the boundary by identity. This exit IS reachable
        // for MCP rejections: a script ENDING on an unawaited MCP call
        // (e.g. last expression `o.x = mcp__server__tool({})`) returns the
        // pending promise inside the transpiler envelope, awaitVM unwraps
        // only the IIFE promise down to the envelope (null-proto, no
        // .then), and the inner promise first settles here. Mirror the
        // per-key marker so the failure value is never a bare
        // success-shaped {error} — but unlike the per-key catch below,
        // without e.detail. For a real MCP failure the raw body text is
        // already in the error string; consumers can parse it. (The
        // marker itself is normal-proto, matching the per-key marker it
        // mirrors — null-proto bought nothing here: the VM's
        // Object.prototype is frozen by hardenVMIntrinsics, and the host
        // .then-probes only the envelope, never the inner value. Note
        // util.inspect still prefixes BOTH markers' tool_result
        // renderings — the frozen intrinsics accessorize
        // Object.prototype.constructor, defeating inspect's plain-object
        // fast path regardless of prototype; the realm-safe fix would be
        // a host-side rebuild of this value, deliberately
        // not added at this boundary.)
        // One await either way: how long leftover code's calls count as the script's depends on it.
        try { if (isPlainPromise(v)) v = await v; else await undefined } catch (e) {
          if (own(e, 'name') === '${var_11}') {
            const failure = { error: wordsOf(e), mcpToolError: true }
            const t = own(e, 'toolName')
            if (typeof t === 'string') {
              _defineProperty(failure, 'toolName', { value: t, writable: true, enumerable: true, configurable: true })
            }
            return {__proto__: null, v: { ...failure, error: copiedErrorOf(e) }}
          }
          return {__proto__: null, v: { error: copiedErrorOf(e) }}
        }
        const shown = []
        const set = (o, k, value) => _defineProperty(o, k, { __proto__: null, value, writable: true, enumerable: true, configurable: true })
        // Not a view: listing a typed array's keys costs one string per element.
        if (typeof v === 'object' && quiet(v) && !_isError(v) && !_isArray(v) && !_isView(v)) {
          try {
            for (const k of _keys(v)) {
              const val = own(v, k)
              if (!isPlainPromise(val)) continue
              let value
              try { value = await val } catch (e) {
                // o.*-assigned promises are awaited only here, at return
                // time — there is no script left to throw into, so a
                // rejected MCP call can't keep the throw contract on this
                // path. Second-best: carry the marker + toolName so the
                // failure value is discriminable from data (a bare {error}
                // is exactly the success-shaped value the MCP throw
                // contract exists to eliminate).
                value = { error: wordsOf(e) }
                if (own(e, 'name') === '${var_12}') {
                  value = { error: value.error, mcpToolError: true }
                  const t = own(e, 'toolName')
                  if (typeof t === 'string') {
                    _defineProperty(value, 'toolName', { value: t, writable: true, enumerable: true, configurable: true })
                  }
                  // _throwMcpVM's error carries .detail already parsed (VM-realm).
                  const d = own(e, 'detail')
                  if (d !== null && typeof d === 'object') {
                    _defineProperty(value, 'detail', { value: d, writable: true, enumerable: true, configurable: true })
                  }
                }
                if (typeof errorOf(e) !== 'string') set(shown, shown.length, [value, e])
              }
              // The script may still be running: what it put there during the wait stays.
              if (own(v, k) !== val) continue
              _defineProperty(v, k, { value, writable: true, enumerable: true, configurable: true })
            }
          } catch {}
        }
        try {
          const copy = cloneFn(v)
          for (let i = 0; i < shown.length; i++) {
            // cloneFn keeps one record of its copies, so this finds the failure inside `copy` if it is there.
            // A copy that fails leaves half-made ones in that record, so the rest keep the fixed words.
            try {
              const member = cloneFn(shown[i][0])
              if (own(member, 'error') === '<unprintable thrown value>') set(member, 'error', cloneFn(errorOf(shown[i][1])))
            } catch { break }
          }
          return {__proto__: null, v: copy}
        } catch { return {__proto__: null, v: undefined} }
      },
      // In an envelope, so that a returned value's then is not read again. The first await keeps the count of awaits.
      awaitVM: async (v) => { await undefined; return {__proto__: null, v: await v} },
      // ENTRY trampoline for every host function VM code can call through
      // Sealers.fn. Invariant: VM code only ever [[Call]]s this VM-realm
      // arrow, never hostFn itself, so an engine error raised on entering the
      // callee (stack exhaustion) is created in THIS realm; and whatever
      // hostFn throws — a host DOMException from atob, a VMContextPoisonedError,
      // a throwVM Error, or an engine RangeError raised inside the host frame —
      // is caught HERE and rebuilt as a VM Error from a primitive string. The
      // catch runs no host code: _errStr reads .message VM-side (a host-side
      // read would hand a Proxy trap a host-realm args array, §10.5.12 —
      // pinned by the poison-proxy suite in vmContextEscape.test.ts) and
      // _apply/_Error are the captured intrinsics, so a secondary failure
      // inside the catch is VM-realm too. Ordinary (non-null-proto) arrow: its
      // constructor chain is this realm's Function, like wrap()'s products.
      // (wrap/wrapN/resolveDeep above enter their host functions directly,
      // inside VM-side try/catch blocks whose catch yields only VM-realm
      // values; the thrown host value never reaches the script there either.)
      sealFn: (hostFn) => (...args) => {
        try { return _apply(hostFn, undefined, args) }
        catch (e) { throw new _Error(_errStr(e)) }
      },
      // Capped index copy into a fresh array of the same kind; an index read on
      // a typed array reaches no accessor and no prototype. undefined for a
      // kind this literal does not know.
      rebuildTypedArray: (v) => {
        const C = _taCtors[_apply(_taName, v, [])]
        if (C === undefined) return undefined
        const length = _apply(_taLength, v, [])
        const n = _min(length, ${var_13})
        const out = new C(n)
        for (let i = 0; i < n; i++) out[i] = v[i]
        return _markTruncated(out, length)
      },
      // A DataView's ArrayBuffer sits in an internal slot, not a property, and
      // host inspect prints it: copy the bytes (capped) into a fresh buffer.
      // byteLength throws for a detached buffer.
      rebuildDataView: (v) => {
        const length = _apply(_dvByteLength, v, [])
        const n = _min(length, ${var_14})
        const src = new _Uint8Array(_apply(_dvBuffer, v, []), _apply(_dvByteOffset, v, []), n)
        const buf = new _ArrayBuffer(n)
        const dst = new _Uint8Array(buf)
        for (let i = 0; i < n; i++) dst[i] = src[i]
        return _markTruncated(new _DataView(buf), length)
      },
      // As rebuildDataView. A detached buffer has length 0, and a Uint8Array
      // over it throws.
      rebuildArrayBuffer: (v) => {
        const length = _apply(_abByteLength, v, [])
        const n = _min(length, ${var_15})
        const src = new _Uint8Array(v, 0, n)
        const buf = new _ArrayBuffer(n)
        const dst = new _Uint8Array(buf)
        for (let i = 0; i < n; i++) dst[i] = src[i]
        return _markTruncated(buf, length)
      },
      rebuildDate: (v) => new _Date(_apply(_dateGetTime, v, [])),
      // Host inspect prints "<items unknown>" for either, so an empty one
      // renders as the script's did.
      weakMapNew: () => new _WeakMap(),
      weakSetNew: () => new _WeakSet(),
      // Rebuilt from its slots, flag by flag (see _reFlags). lastIndex is always
      // an own data property, so the descriptor read finds it.
      rebuildRegExp: (v) => {
        let flags = ''
        for (let i = 0; i < _reFlags.length; i++) {
          if (_apply(_reFlags[i][1], v, [])) flags += _reFlags[i][0]
        }
        const out = new _RegExp(_apply(_reSource, v, []), flags)
        const last = _gOPD(v, 'lastIndex')
        if (last !== undefined && typeof last.value === 'number') out.lastIndex = last.value
        return out
      },
      // A fresh Error of the source's class, from primitives. stack is always
      // overwritten: the engine's own names this builder's frames. Listing the
      // keys last fills in the lazy properties here (see readError).
      rebuildError: (className, message, name, stack) => {
        const C = _errorCtors[className] ?? _Error
        const out = C === _AggregateError
          ? new C([], message)
          : C === _SuppressedError
            ? new C(undefined, undefined, message)
            : new C(message)
        if (typeof name === 'string' && name !== (className ?? 'Error')) {
          _defineProperty(out, 'name', { value: name, writable: true, configurable: true })
        }
        _defineProperty(out, 'stack', {
          value: typeof stack === 'string' ? stack : undefined,
          writable: true, configurable: true,
        })
        _ownKeys(out)
        return out
      },
      // What the host needs of a script's Error, read here and not from a host
      // frame. JavaScriptCore builds an Error's own stack on the first listing of
      // its keys or read of its stack, and reads name and message as text to do it.
      // Where that would run script code, it lists only enumerable keys and takes no stack. Under V8 the stack
      // is formatted in the frame that first reads it, so the reads are here too.
      // Lists the keys first, then takes message, name and
      // stack as text (a string as it is; a number, boolean or bigint coerced;
      // anything else undefined) and at most MAX_VM_ARRAY_LENGTH string keys.
      // undefined if any of it throws.
      readError: (e, hasTraps) => {
        try {
          const isQuiet = _readsQuietly(e, 'name', hasTraps) && _readsQuietly(e, 'message', hasTraps)
          if (isQuiet) _ownKeys(e)
          const text = (key) => {
            const d = _gOPD(e, key)
            const value = d !== undefined && 'value' in d ? d.value : undefined
            const kind = typeof value
            return kind === 'string' ? value
              : kind === 'number' || kind === 'boolean' || kind === 'bigint' ? _String(value)
              : undefined
          }
          const read = { __proto__: null, message: text('message'), name: text('name'), stack: isQuiet ? text('stack') : undefined, keys: [] }
          const all = isQuiet ? _ownKeys(e) : _keys(e)
          for (let i = 0; i < all.length && read.keys.length < ${var_16}; i++) {
            if (typeof all[i] === 'string' && (isQuiet || !(all[i] in _stackKeys))) read.keys[read.keys.length] = all[i]
          }
          return read
        } catch { return undefined }
      },
      // What the model reads where a value could not be copied. Plain words,
      // fixed and short, made here.
      promiseWords: '[a promise that was not awaited: add await to get its value]',
      droppedWords: (what) => '[' + what + ' that could not be copied out of the script]',
      mapEntries: (m) => _drain(_apply(_mapEntries, m, []), _mapIterNext),
      setValues: (s) => _drain(_apply(_setValues, s, []), _setIterNext),
      mapNew: (m) => _markTruncated(new _Map(), _apply(_mapSize, m, [])),
      setNew: (s) => _markTruncated(new _Set(), _apply(_setSize, s, [])),
      // Error prototype to class name: no property of the source is read for it.
      errorNames: new _Map(_errorClasses.map(C => [C.prototype, C.name])),
      // Bare, unlike the two below: it only gets primitive strings, so it runs no script code.
      Err: Error,
      // VM frames around the intrinsics: see Sealers.toStr. Strict, so a script's
      // method never gets one as .caller. No tail call: it would drop the frame.
      stringify: (v, r, sp) => { 'use strict'; const str = _stringify(v, r, sp); return str },
      toStr: (v) => { 'use strict'; const str = _String(v); return str },
      errMsg: _errStr,
      errStack: _errStack,
      }
    })()
