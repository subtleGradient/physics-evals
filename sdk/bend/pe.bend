# pe.bend: the physics-evals protocol (docs/PROTOCOL.md) for theories written in Bend 2.
#
#   import Base
#   import ./pe_sdk/pe.bend as PE
#
#   def answer(+ctx: PE.Ctx, +observable: String, +request: PE.Json) -> PE.Reply:
#     match String.eq(observable, "orbit.perihelion_advance"):
#       case True{}:
#         +gm = (PE.constant(ctx, "G") * PE.input_f32(request, "central_mass_kg") : F32)
#         PE.output("advance_rad_per_orbit", [gm])
#       case False{}:
#         PE.Abstain{"not this theory's question"}
#
#   def main() -> IO(Unit):
#     PE.serve(~answer)
#
# The harness copies this directory into the build as pe_sdk/ (harness/theory.py, ensure_built); for local work, link
# it: ln -s ../../sdk/bend theories/<row>/pe_sdk.  Like sdk/python/pe_theory.py it is plumbing, not physics, and is not
# charged to the row.
#
# Numbers.  Base has F32 (with exp, log, sin, pow, ...) and no F64.  A JSON number is kept as its text (JNum), so
# nothing is lost in parsing: f32 / f32s read it as F32 with Base's F32.read, and a row that needs double precision
# can hand the text to an F64 library of its own.  Outputs written from F32 carry F32.show's shortest round-trip
# digits; JNum{text} lets a row write any decimal text it computed itself.  Infinities and NaN are written as
# Infinity / -Infinity / NaN, which the harness's JSON reader accepts.
#
# The loop, the parser and the printer are @unsafe (unbounded recursion: the loop runs as long as the harness asks).
# A check of the row therefore reports SOME PROOFS FAIL naming serve and the defs that rely on it; that does not stop
# `bend main.bend -o ...` from building.

import Base

# JSON values
# -----------

type Json is Data:
  JNull{}
  JBool{value: Bool}
  JNum{text: String}
  JStr{value: String}
  JArr{items: List<&2, Json>}
  JObj{fields: List<&2, Field>}

# One member of an object.  (A pair A & B is affine; a Data list needs a Data element.)
type Field is Data:
  Field{key: String, value: Json}

# What the hello message told the theory: the measured constants and the declared parameters (two JSON objects).
type Ctx is Data:
  Ctx{constants: Json, parameters: Json}

# The answer to one predict message.
#   Outputs{o}            o = {"name": [numbers], ...}  (output, outputs, number, numbers, field build it)
#   Uncertain{o, s, k}    also the theory's own 1-sigma (same shape as o) and the number of parameters fitted to the
#                         calibration data
#   Abstain{reason}       the theory says nothing about this question
#   Failure{message}      the theory tried and failed
type Reply is Data:
  Outputs{outputs: Json}
  Uncertain{outputs: Json, sigma: Json, fitted: U32}
  Abstain{reason: String}
  Failure{message: String}

# Reading values
# --------------

def key.pick(same: Bool, here: Json, later: Json) -> Json:
  match same:
    case True{}:
      here
    case False{}:
      later

def key.find(fields: List<&2, Field>, +key: String) -> Json:
  match fields:
    case Nil{}:
      JNull{}
    case Con{Field{k, v}, rest}:
      key.pick(String.eq(k, key), v, key.find(rest, key))

# The field 'key' of an object, JNull when it has none or the value is not an object.
def get(j: Json, +key: String) -> Json:
  match j:
    case JObj{fields}:
      key.find(fields, key)
    case _:
      JNull{}

def at.go(i: Nat, items: List<&2, Json>) -> Json:
  match i items:
    case _ Nil{}:
      JNull{}
    case 0n Con{h, _}:
      h
    case 1n+p Con{_, t}:
      at.go(p, t)

# Element i of an array, JNull past its end or when the value is not an array.
def at(j: Json, i: Nat) -> Json:
  match j:
    case JArr{items}:
      at.go(i, items)
    case _:
      JNull{}

def nan() -> F32:
  (0.0 / 0.0 : F32)

def read.f32(m: Maybe<&2, F32>) -> F32:
  match m:
    case None{}:
      nan()
    case Some{x}:
      x

def f32.num(j: Json) -> F32:
  match j:
    case JNum{text}:
      read.f32(F32.read(text))
    case _:
      nan()

# A number as F32.  A one-element list is read as its element (scalars may be sent either way); anything else is NaN.
def f32(j: Json) -> F32:
  match j:
    case JNum{text}:
      read.f32(F32.read(text))
    case JArr{Con{h, Nil{}}}:
      f32.num(h)
    case _:
      nan()

def f32s.go(items: List<&2, Json>) -> List<&2, F32>:
  match items:
    case Nil{}:
      []
    case Con{h, t}:
      f32.num(h) <> f32s.go(t)

# A list of numbers as F32.  A bare number is read as a one-element list; anything else is empty.
def f32s(j: Json) -> List<&2, F32>:
  match j:
    case JNum{text}:
      [read.f32(F32.read(text))]
    case JArr{items}:
      f32s.go(items)
    case _:
      []

# The text of a JSON string, or of a number as it was written; "" for anything else.
def text(j: Json) -> String:
  match j:
    case JStr{s}:
      s
    case JNum{s}:
      s
    case _:
      ""

def length(j: Json) -> Nat:
  match j:
    case JArr{items}:
      List.length(&2, Json, items)
    case JObj{fields}:
      List.length(&2, Field, fields)
    case _:
      0n

def is_null(j: Json) -> Bool:
  match j:
    case JNull{}:
      True{}
    case _:
      False{}

# Request helpers.  'request' is the whole predict message.
def inputs(request: Json) -> Json:
  get(request, "inputs")

def input(request: Json, +name: String) -> Json:
  get(get(request, "inputs"), name)

def input_f32(request: Json, +name: String) -> F32:
  f32(input(request, name))

def input_f32s(request: Json, +name: String) -> List<&2, F32>:
  f32s(input(request, name))

def has_input(request: Json, +name: String) -> Bool:
  Bool.not(is_null(input(request, name)))

def wanted.n(j: Json) -> Nat:
  match j:
    case JNum{text}:
      F32.to_nat(read.f32(F32.read(text)))
    case _:
      1n

# How many values output 'name' asks for (its "n"; 1 when not given).
def wanted(request: Json, +name: String) -> Nat:
  wanted.n(get(get(get(request, "outputs"), name), "n"))

# The calibration block (JNull when the eval offers none): {"inputs", "targets", "sigma"}.
def calibration(request: Json) -> Json:
  get(request, "calibration")

def constant(ctx: Ctx, +name: String) -> F32:
  match ctx:
    case Ctx{c, _}:
      f32(get(c, name))

def parameter(ctx: Ctx, +name: String) -> F32:
  match ctx:
    case Ctx{_, p}:
      f32(get(p, name))

# The JSON text of a constant or a parameter, for a row that reads it at higher precision itself.
def constant_text(ctx: Ctx, +name: String) -> String:
  match ctx:
    case Ctx{c, _}:
      text(get(c, name))

def parameter_text(ctx: Ctx, +name: String) -> String:
  match ctx:
    case Ctx{_, p}:
      text(get(p, name))

# Building replies
# ----------------

def number.fix.is(inf: Bool, minus: Bool, nan: Bool, s: String) -> String:
  match inf minus nan:
    case True{} _ _:
      "Infinity"
    case False{} True{} _:
      "-Infinity"
    case False{} False{} True{}:
      "NaN"
    case False{} False{} False{}:
      s

def number.fix(+s: String) -> String:
  number.fix.is(String.eq(s, "inf"), String.eq(s, "-inf"), String.eq(s, "nan") || String.eq(s, "-nan"), s)

def number(x: F32) -> Json:
  JNum{number.fix(F32.show(x))}

def numbers.go(xs: List<F32>) -> List<&2, Json>:
  match xs:
    case Nil{}:
      []
    case Con{+h, t}:
      number(h) <> numbers.go(t)

def numbers(xs: List<F32>) -> Json:
  JArr{numbers.go(xs)}

def field(name: String, value: Json) -> Field:
  Field{name, value}

# {"name": [xs]} as a reply.
def output(name: String, xs: List<F32>) -> Reply:
  Outputs{JObj{[Field{name, numbers(xs)}]}}

def named.go(named: List<(String & List<F32>)>) -> List<&2, Field>:
  match named:
    case Nil{}:
      []
    case Con{(name, xs), t}:
      Field{name, numbers(xs)} <> named.go(t)

def named.json(named: List<(String & List<F32>)>) -> Json:
  JObj{named.go(named)}

# {"name1": [..], "name2": [..]} as a reply.
def outputs(named: List<(String & List<F32>)>) -> Reply:
  Outputs{named.json(named)}

# Outputs with the theory's own 1-sigma and the number of parameters fitted to the calibration data.
def uncertain(values: List<(String & List<F32>)>, sigma: List<(String & List<F32>)>, fitted: U32) -> Reply:
  Uncertain{named.json(values), named.json(sigma), fitted}

def abstain(reason: String) -> Reply:
  Abstain{reason}

def failure(message: String) -> Reply:
  Failure{message}

# Writing JSON
# ------------

def hex.digit.if(small: Bool, +d: U32) -> Char:
  match small:
    case True{}:
      Chr{(d + 48 : U32)}
    case False{}:
      Chr{(d + 87 : U32)}

def hex.digit(+d: U32) -> Char:
  hex.digit.if((d < 10 : U32), d)

def escape.u(+x: U32) -> String:
  "\\u00" ++ SCon{hex.digit((x / 16 : U32)), SCon{hex.digit((x % 16 : U32)), SNil{}}}

def escape.plain(+x: U32, control: Bool) -> String:
  match control:
    case True{}:
      escape.u(x)
    case False{}:
      SCon{Chr{x}, SNil{}}

def escape.char(c: Char) -> String:
  match c:
    case Chr{34}:
      "\\\""
    case Chr{92}:
      "\\\\"
    case Chr{10}:
      "\\n"
    case Chr{13}:
      "\\r"
    case Chr{9}:
      "\\t"
    case Chr{+x}:
      escape.plain(x, (x < 32 : U32))

def escape.go(s: String) -> String:
  match s:
    case SNil{}:
      "\""
    case SCon{c, t}:
      escape.char(c) ++ escape.go(t)

def quote(s: String) -> String:
  "\"" ++ escape.go(s)

@unsafe def show.items(first: Bool, items: List<&2, Json>) -> String:
  match items:
    case Nil{}:
      "]"
    case Con{h, t}:
      show.sep(first) ++ show(h) ++ show.items(False{}, t)

@unsafe def show.fields(first: Bool, fields: List<&2, Field>) -> String:
  match fields:
    case Nil{}:
      "}"
    case Con{Field{k, v}, t}:
      show.sep(first) ++ quote(k) ++ ":" ++ show(v) ++ show.fields(False{}, t)

def show.sep(first: Bool) -> String:
  match first:
    case True{}:
      ""
    case False{}:
      ","

def show.bool(b: Bool) -> String:
  match b:
    case True{}:
      "true"
    case False{}:
      "false"

# Compact JSON text of a value.
@unsafe def show(j: Json) -> String:
  match j:
    case JNull{}:
      "null"
    case JBool{b}:
      show.bool(b)
    case JNum{s}:
      s
    case JStr{s}:
      quote(s)
    case JArr{items}:
      "[" ++ show.items(True{}, items)
    case JObj{fields}:
      "{" ++ show.fields(True{}, fields)

# The reply message for request id 'id'.
@unsafe def reply.json(id: Json, r: Reply) -> Json:
  match r:
    case Outputs{o}:
      JObj{[Field{"id", id}, Field{"outputs", o}]}
    case Uncertain{o, s, k}:
      JObj{[Field{"id", id}, Field{"outputs", o}, Field{"sigma", s}, Field{"fitted", JNum{U32.show(k)}}]}
    case Abstain{why}:
      JObj{[Field{"id", id}, Field{"abstain", JStr{why}}]}
    case Failure{why}:
      JObj{[Field{"id", id}, Field{"error", JStr{why}}]}

# Reading JSON
# ------------

type Parsed is Data:
  Got{value: Json, rest: String}
  Bad{}

def is_ws(+c: U32) -> Bool:
  U32.is_eq(c, 32) || U32.is_eq(c, 10) || U32.is_eq(c, 13) || U32.is_eq(c, 9)

@unsafe def skip(s: String) -> String:
  match s:
    case SNil{}:
      SNil{}
    case SCon{Chr{+c}, t}:
      skip.if(is_ws(c), c, t)

@unsafe def skip.if(ws: Bool, +c: U32, t: String) -> String:
  match ws:
    case True{}:
      skip(t)
    case False{}:
      SCon{Chr{c}, t}

def is_num(+c: U32) -> Bool:
  ((c >= 48 : U32) && (c <= 57 : U32)) || U32.is_eq(c, 45) || U32.is_eq(c, 43) || U32.is_eq(c, 46)
    || U32.is_eq(c, 101) || U32.is_eq(c, 69)

def is_word(+c: U32) -> Bool:
  ((c >= 97 : U32) && (c <= 122 : U32)) || ((c >= 65 : U32) && (c <= 90 : U32))

# Splits the leading run of number characters (numeric) or of letters (for true, false, null, NaN, Infinity) off s:
# (run, rest).
@unsafe def span(+numeric: Bool, s: String, acc: String) -> String & String:
  match s:
    case SNil{}:
      (String.reverse(acc), SNil{})
    case SCon{Chr{+c}, t}:
      span.if(numeric, span.takes(numeric, c), c, t, acc)

def span.takes(numeric: Bool, +c: U32) -> Bool:
  match numeric:
    case True{}:
      is_num(c)
    case False{}:
      is_word(c)

@unsafe def span.if(numeric: Bool, take: Bool, +c: U32, t: String, acc: String) -> String & String:
  match take:
    case True{}:
      span(numeric, t, SCon{Chr{c}, acc})
    case False{}:
      (String.reverse(acc), SCon{Chr{c}, t})

def string.escape.is(n: Bool, t: Bool, r: Bool, b: Bool, f: Bool, e: U32) -> U32:
  match n t r b f:
    case True{} _ _ _ _:
      10
    case False{} True{} _ _ _:
      9
    case False{} False{} True{} _ _:
      13
    case False{} False{} False{} True{} _:
      8
    case False{} False{} False{} False{} True{}:
      12
    case False{} False{} False{} False{} False{}:
      e

def string.escape(+e: U32) -> U32:
  string.escape.is(U32.is_eq(e, 110), U32.is_eq(e, 116), U32.is_eq(e, 114), U32.is_eq(e, 98), U32.is_eq(e, 102), e)

def hex.value.if(digit: Bool, +c: U32) -> U32:
  match digit:
    case True{}:
      (c - 48 : U32)
    case False{}:
      ((c .|. 32 : U32) - 87 : U32)

def hex.value(+c: U32) -> U32:
  hex.value.if((c <= 57 : U32), c)

# A JSON string body after its opening quote: (text, rest after the closing quote), or Bad.
@unsafe def string.body(s: String, acc: String) -> Parsed:
  match s:
    case SNil{}:
      Bad{}
    case SCon{Chr{34}, t}:
      Got{JStr{String.reverse(acc)}, t}
    case SCon{Chr{92}, SCon{Chr{117}, SCon{Chr{+a}, SCon{Chr{+b}, SCon{Chr{+c}, SCon{Chr{+d}, t}}}}}}:
      string.body(t, SCon{Chr{(((hex.value(a) * 16 + hex.value(b)) * 16 + hex.value(c)) * 16 + hex.value(d) : U32)}, acc})
    case SCon{Chr{92}, SCon{Chr{+e}, t}}:
      string.body(t, SCon{Chr{string.escape(e)}, acc})
    case SCon{c, t}:
      string.body(t, SCon{c, acc})

@unsafe def word(w: String & String) -> Parsed:
  match w:
    case (+name, rest):
      word.is(String.eq(name, "true"), String.eq(name, "false"), String.eq(name, "null"), name, rest)

@unsafe def word.is(t: Bool, f: Bool, n: Bool, name: String, rest: String) -> Parsed:
  match t f n:
    case True{} _ _:
      Got{JBool{True{}}, rest}
    case False{} True{} _:
      Got{JBool{False{}}, rest}
    case False{} False{} True{}:
      Got{JNull{}, rest}
    case False{} False{} False{}:
      Got{JNum{name}, rest}

@unsafe def number.token(w: String & String) -> Parsed:
  match w:
    case (s, rest):
      number.word(s, rest)

# A number, or -Infinity / NaN / Infinity, which Python's JSON writer emits for non-finite floats.
@unsafe def number.word(s: String, rest: String) -> Parsed:
  match s:
    case SCon{Chr{45}, SNil{}}:
      number.infinity(span(False{}, rest, ""))
    case _:
      Got{JNum{s}, rest}

@unsafe def number.infinity(w: String & String) -> Parsed:
  match w:
    case (name, rest):
      Got{JNum{"-" ++ name}, rest}

# Parses one value at the start of s (after white space).
@unsafe def value(s: String) -> Parsed:
  value.at(skip(s))

@unsafe def value.at(s: String) -> Parsed:
  match s:
    case SNil{}:
      Bad{}
    case SCon{Chr{34}, t}:
      string.body(t, "")
    case SCon{Chr{91}, t}:
      array.first(skip(t))
    case SCon{Chr{123}, t}:
      object.first(skip(t))
    case SCon{Chr{+c}, t}:
      value.scalar(is_num(c), SCon{Chr{c}, t})

@unsafe def value.scalar(numeric: Bool, s: String) -> Parsed:
  match numeric:
    case True{}:
      number.token(span(True{}, s, ""))
    case False{}:
      word(span(False{}, s, ""))

@unsafe def array.first(s: String) -> Parsed:
  match s:
    case SCon{Chr{93}, t}:
      Got{JArr{[]}, t}
    case _:
      array.item(value(s), [])

@unsafe def array.item(p: Parsed, acc: List<&2, Json>) -> Parsed:
  match p:
    case Bad{}:
      Bad{}
    case Got{v, rest}:
      array.next(skip(rest), v <> acc)

@unsafe def array.next(s: String, acc: List<&2, Json>) -> Parsed:
  match s:
    case SCon{Chr{44}, t}:
      array.item(value(t), acc)
    case SCon{Chr{93}, t}:
      Got{JArr{List.reverse(&2, Json, acc)}, t}
    case _:
      Bad{}

@unsafe def object.first(s: String) -> Parsed:
  match s:
    case SCon{Chr{125}, t}:
      Got{JObj{[]}, t}
    case _:
      object.key(s, [])

@unsafe def object.key(s: String, acc: List<&2, Field>) -> Parsed:
  match s:
    case SCon{Chr{34}, t}:
      object.colon(string.body(t, ""), acc)
    case _:
      Bad{}

@unsafe def object.colon(p: Parsed, acc: List<&2, Field>) -> Parsed:
  match p:
    case Bad{}:
      Bad{}
    case Got{k, rest}:
      object.value(text(k), skip(rest), acc)

@unsafe def object.value(k: String, s: String, acc: List<&2, Field>) -> Parsed:
  match s:
    case SCon{Chr{58}, t}:
      object.item(k, value(t), acc)
    case _:
      Bad{}

@unsafe def object.item(k: String, p: Parsed, acc: List<&2, Field>) -> Parsed:
  match p:
    case Bad{}:
      Bad{}
    case Got{v, rest}:
      object.next(skip(rest), Field{k, v} <> acc)

@unsafe def object.next(s: String, acc: List<&2, Field>) -> Parsed:
  match s:
    case SCon{Chr{44}, t}:
      object.key(skip(t), acc)
    case SCon{Chr{125}, t}:
      Got{JObj{List.reverse(&2, Field, acc)}, t}
    case _:
      Bad{}

@unsafe def parse.done(p: Parsed) -> Maybe<&2, Json>:
  match p:
    case Bad{}:
      None{}
    case Got{v, rest}:
      parse.end(v, skip(rest))

def parse.end(v: Json, rest: String) -> Maybe<&2, Json>:
  match rest:
    case SNil{}:
      Some{v}
    case _:
      None{}

# One JSON text (a whole line), or None when it is not valid JSON.
@unsafe def parse(s: String) -> Maybe<&2, Json>:
  parse.done(value(s))

# The protocol loop
# -----------------

def line.max() -> U32:
  67108864

# What a line asks for.
type Step is Data:
  SEnd{}
  SMore{head: String}
  SSkip{}
  SBad{}
  SHello{ctx: Ctx}
  SPredict{id: Json, observable: String, request: Json}

def step.is(+message: Json, hello: Bool, predict: Bool, bye: Bool) -> Step:
  match hello predict bye:
    case True{} _ _:
      SHello{Ctx{get(message, "constants"), get(message, "parameters")}}
    case False{} True{} _:
      SPredict{get(message, "id"), text(get(message, "observable")), message}
    case False{} False{} True{}:
      SEnd{}
    case False{} False{} False{}:
      SSkip{}

def step.kind(+message: Json, +kind: String) -> Step:
  step.is(message, String.eq(kind, "hello"), String.eq(kind, "predict"), String.eq(kind, "bye"))

def step.parsed(m: Maybe<&2, Json>) -> Step:
  match m:
    case None{}:
      SBad{}
    case Some{+message}:
      step.kind(message, text(get(message, "type")))

@unsafe def step.blank(blank: Bool, line: String) -> Step:
  match blank:
    case True{}:
      SSkip{}
    case False{}:
      step.parsed(parse(line))

def step.line(+line: String, eof: Bool, whole: Bool) -> Step:
  match eof whole:
    case True{} _:
      SEnd{}
    case False{} False{}:
      SMore{line}
    case False{} True{}:
      step.blank(String.is_empty(String.trim(line)), line)

# Where the loop is: about to read (with the start of a line too long for one read), or holding what was read.
type Loop is Type:
  LRead{ctx: Ctx, file: File, head: String}
  LGot{ctx: Ctx, head: String, got: File & Result<&1, &1, U32 & String, String>}
  LStep{ctx: Ctx, file: File, step: Step}

@unsafe def serve.go(~handle: @+ctx:Ctx -> @+observable:String -> @+request:Json -> Reply, at: Loop) -> IO(Unit):
  match at:
    case LRead{ctx, f, head}:
      IO.bind(File & Result<&1, &1, U32 & String, String>, Unit, File.read_line(f, line.max()),
        got => serve.go(~handle, LGot{ctx, head, got}))
    case LGot{ctx, head, (f, Fail{_})}:
      File.close(f)
    case LGot{ctx, head, (f, Done{+piece})}:
      serve.go(~handle, LStep{ctx, f, step.line(head ++ piece, String.is_empty(piece), String.ends_with(piece, "\n"))})
    case LStep{ctx, f, SEnd{}}:
      File.close(f)
    case LStep{ctx, f, SMore{head}}:
      serve.go(~handle, LRead{ctx, f, head})
    case LStep{ctx, f, SSkip{}}:
      serve.go(~handle, LRead{ctx, f, ""})
    case LStep{ctx, f, SBad{}}:
      do IO<Unit>:
        IO.print_err("pe.bend: a line that is not JSON was ignored")
        serve.go(~handle, LRead{ctx, f, ""})
    case LStep{_, f, SHello{ctx}}:
      do IO<Unit>:
        IO.print("{\"type\":\"ready\"}")
        serve.go(~handle, LRead{ctx, f, ""})
    case LStep{+ctx, f, SPredict{id, +observable, +request}}:
      do IO<Unit>:
        IO.print(show(reply.json(id, handle(ctx, observable, request))))
        serve.go(~handle, LRead{ctx, f, ""})

# Runs the protocol on standard input and output: hello, then a reply from handle(ctx, observable, request) for every
# predict, until bye or the end of the input.
@unsafe def serve(~handle: @+ctx:Ctx -> @+observable:String -> @+request:Json -> Reply) -> IO(Unit):
  do IO<Unit>:
    f : File <- IO.try(File, File.open("/dev/stdin", "r"))
    serve.go(~handle, LRead{Ctx{JObj{[]}, JObj{[]}}, f, ""})
