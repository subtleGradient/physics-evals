# pe.bend: the physics-evals protocol (docs/PROTOCOL.md) for theories written in Bend 2.
#
#   import Base
#   import ./pe_sdk/pe.bend as PE
#
#   def perihelion(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
#     +gm = (PE.constant_or(hello, "G", 0.0) * PE.num_or(PE.inputs(request), "central_mass_kg", 0.0) : F32)
#     PE.output("advance_rad_per_orbit", [gm])
#
#   def answer.is(+hello: PE.Hello, +request: PE.Request, orbit: Bool) -> PE.Reply:
#     match orbit:
#       case True{}:
#         perihelion(hello, request)
#       case False{}:
#         PE.abstain("this theory says nothing about that")
#
#   def answer(+hello: PE.Hello, +request: PE.Request) -> PE.Reply:
#     answer.is(hello, request, PE.asks(request, "orbit.perihelion_advance"))
#
#   def main() -> IO(Unit):
#     PE.serve(~answer)
#
# The harness's build copies this directory into the row's build as pe_sdk/ (harness/theory.py, ensure_built).  For
# work by hand, link it: ln -s ../../sdk/bend theories/<row>/pe_sdk (a link is not one of the row's files).  Like
# sdk/python/pe_theory.py this is plumbing, not physics: it is not charged to the row.  Vendored libraries
# (lib/VENDORED.md) come with it, also uncharged: import ./pe_sdk/lib/linalg/linalg.bend as LA
#
# The theory sees typed values: a Hello (constants and parameters), a Request (observable, inputs, the outputs asked
# for, the calibration data) and answers a Reply.  Inputs, targets, sigma, constants and parameters are each a Values
# (name -> value), read with num / nums / rows / str / has, which answer a Maybe; num_or / nums_or take a default.
# The JSON value type (Json) and its readers stay available as an escape hatch: json(values, name).
#
# Numbers.  Base has F32 (add ... div, sqrt, exp, log, pow, sin, atan2, ...) and no F64.  The SDK keeps every number
# as the text it was sent in: num / nums read it with Base's F32.read; num_text gives the text itself, for a row that
# carries an F64 library of its own (in its own files, and so charged).  Values written from F32 carry F32.show's
# shortest round-trip digits (about 7 significant); OutputText writes decimal text the row computed itself.
# Infinities and NaN are written as Infinity / -Infinity / NaN, which the harness's JSON reader accepts.  F32 ends
# near 3.4e38 and 1.2e-38 (1.4e-45 subnormal): work in scaled units (eV, fm, solar masses) where SI would overflow.
#
# The loop, the JSON reader and the JSON writer are @unsafe (recursion that no argument bounds: the loop runs as long
# as the harness asks).  'bend main.bend --check-only' therefore reports SOME PROOFS FAIL and names main and the SDK's
# defs; that does not stop 'bend main.bend -o ...' from building.

import Base

# JSON (internal; an escape hatch for inputs of other shapes)
# ----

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

# The protocol's values
# ---------------------

# Named values: inputs, targets, sigma, constants or parameters.
type Values is Data:
  Values{fields: List<&2, Field>}

# What the hello message told the theory: the measured constants it declared and its declared parameters.
type Hello is Data:
  Hello{constants: Values, parameters: Values}

# An output the harness asks for: its name, its unit and how many values.
type OutputSpec is Data:
  OutputSpec{name: String, unit: String, n: Nat}

# Data an eval offers to fit: inputs, measured targets and their 1-sigma errors, under the names of the outputs.
type Calibration is Data:
  Calibration{inputs: Values, targets: Values, sigma: Values}

# One question.
type Request is Data:
  Request{id: String, observable: String, inputs: Values, outputs: List<&2, OutputSpec>,
    calibration: Maybe<&2, Calibration>}

# The values of one output.
type Output is Data:
  Output{name: String, values: List<&2, F32>}
  OutputText{name: String, texts: List<&2, String>}

# The answer to a request.
#   Outputs{values, sigma, fitted}   values: one Output per output asked for; sigma: the theory's own 1-sigma
#                                    uncertainty, same shape ([] for none); fitted: the number of parameters fitted
#                                    to the calibration data (None when nothing was fitted)
#   Abstain{reason}                  the theory says nothing about this question
#   Error{message}                   the theory tried and failed
type Reply is Data:
  Outputs{values: List<&2, Output>, sigma: List<&2, Output>, fitted: Maybe<&2, U32>}
  Abstain{reason: String}
  Error{message: String}

# Reading JSON values (the escape hatch)
# ------------------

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

# Reading named values
# --------------------

def find(v: Values, +name: String) -> Json:
  match v:
    case Values{fields}:
      key.find(fields, name)

def maybe.num(j: Json) -> Maybe<&2, F32>:
  match j:
    case JNum{text}:
      F32.read(text)
    case JArr{Con{JNum{text}, Nil{}}}:
      F32.read(text)
    case _:
      None{}

def maybe.item(j: Json) -> Maybe<&2, F32>:
  match j:
    case JNum{text}:
      F32.read(text)
    case _:
      None{}

def maybe.cons(-A: Data, m: Maybe<&2, A>, rest: Maybe<&2, List<&2, A>>) -> Maybe<&2, List<&2, A>>:
  match m rest:
    case Some{x} Some{xs}:
      Some{x <> xs}
    case _ _:
      None{}

def maybe.nums.go(items: List<&2, Json>) -> Maybe<&2, List<&2, F32>>:
  match items:
    case Nil{}:
      Some{[]}
    case Con{h, t}:
      maybe.cons(F32, maybe.item(h), maybe.nums.go(t))

def maybe.nums(j: Json) -> Maybe<&2, List<&2, F32>>:
  match j:
    case JNum{text}:
      maybe.cons(F32, F32.read(text), Some{[]})
    case JArr{items}:
      maybe.nums.go(items)
    case _:
      None{}

def maybe.row(j: Json) -> Maybe<&2, List<&2, F32>>:
  match j:
    case JArr{row}:
      maybe.nums.go(row)
    case _:
      None{}

def maybe.rows.go(items: List<&2, Json>) -> Maybe<&2, List<&2, List<&2, F32>>>:
  match items:
    case Nil{}:
      Some{[]}
    case Con{h, t}:
      maybe.cons(List<&2, F32>, maybe.row(h), maybe.rows.go(t))

def maybe.rows(j: Json) -> Maybe<&2, List<&2, List<&2, F32>>>:
  match j:
    case JArr{items}:
      maybe.rows.go(items)
    case _:
      None{}

def maybe.str(j: Json) -> Maybe<&2, String>:
  match j:
    case JStr{s}:
      Some{s}
    case _:
      None{}

def maybe.text(j: Json) -> Maybe<&2, String>:
  match j:
    case JNum{s}:
      Some{s}
    case JArr{Con{JNum{s}, Nil{}}}:
      Some{s}
    case _:
      None{}

def maybe.json(j: Json) -> Maybe<&2, Json>:
  match j:
    case JNull{}:
      None{}
    case _:
      Some{j}

# Whether 'name' is given (and not null).
def has(v: Values, +name: String) -> Bool:
  Bool.not(is_null(find(v, name)))

# A number (sent as a number or a one-element list).
def num(v: Values, +name: String) -> Maybe<&2, F32>:
  maybe.num(find(v, name))

# A list of numbers (a bare number reads as a one-element list).
def nums(v: Values, +name: String) -> Maybe<&2, List<&2, F32>>:
  maybe.nums(find(v, name))

# A list of lists of numbers (a table, row by row).
def rows(v: Values, +name: String) -> Maybe<&2, List<&2, List<&2, F32>>>:
  maybe.rows(find(v, name))

# A string.
def str(v: Values, +name: String) -> Maybe<&2, String>:
  maybe.str(find(v, name))

# A number's decimal text exactly as it was sent, for a row that reads it at a higher precision.
def num_text(v: Values, +name: String) -> Maybe<&2, String>:
  maybe.text(find(v, name))

# The raw JSON value, for shapes the readers above do not cover.
def json(v: Values, +name: String) -> Maybe<&2, Json>:
  maybe.json(find(v, name))

def num_or(v: Values, +name: String, d: F32) -> F32:
  Maybe.default(&2, F32, num(v, name), d)

def nums_or(v: Values, +name: String) -> List<&2, F32>:
  Maybe.default(&2, List<&2, F32>, nums(v, name), [])

def names.go(fields: List<&2, Field>) -> List<&2, String>:
  match fields:
    case Nil{}:
      []
    case Con{Field{k, _}, t}:
      k <> names.go(t)

# The names given, in the order sent.
def names(v: Values) -> List<&2, String>:
  match v:
    case Values{fields}:
      names.go(fields)

# Hello and Request
# -----------------

def constants(h: Hello) -> Values:
  match h:
    case Hello{c, _}:
      c

def parameters(h: Hello) -> Values:
  match h:
    case Hello{_, p}:
      p

def constant(h: Hello, +name: String) -> Maybe<&2, F32>:
  num(constants(h), name)

def parameter(h: Hello, +name: String) -> Maybe<&2, F32>:
  num(parameters(h), name)

def constant_or(h: Hello, +name: String, d: F32) -> F32:
  num_or(constants(h), name, d)

def parameter_or(h: Hello, +name: String, d: F32) -> F32:
  num_or(parameters(h), name, d)

def observable(r: Request) -> String:
  match r:
    case Request{_, o, _, _, _}:
      o

# Whether the request is for this observable.
def asks(r: Request, name: String) -> Bool:
  String.eq(observable(r), name)

def inputs(r: Request) -> Values:
  match r:
    case Request{_, _, i, _, _}:
      i

def outputs(r: Request) -> List<&2, OutputSpec>:
  match r:
    case Request{_, _, _, o, _}:
      o

def calibration(r: Request) -> Maybe<&2, Calibration>:
  match r:
    case Request{_, _, _, _, c}:
      c

def spec.n(s: OutputSpec) -> Nat:
  match s:
    case OutputSpec{_, _, n}:
      n

def spec.name(s: OutputSpec) -> String:
  match s:
    case OutputSpec{name, _, _}:
      name

def wanted.pick(here: Bool, n: Nat, later: Nat) -> Nat:
  match here:
    case True{}:
      n
    case False{}:
      later

def wanted.go(specs: List<&2, OutputSpec>, +name: String) -> Nat:
  match specs:
    case Nil{}:
      0n
    case Con{OutputSpec{k, _, +n}, t}:
      wanted.pick(String.eq(k, name), n, wanted.go(t, name))

# How many values output 'name' asks for (0 when it is not asked for).
def wanted(r: Request, +name: String) -> Nat:
  wanted.go(outputs(r), name)

def calibration.inputs(c: Calibration) -> Values:
  match c:
    case Calibration{i, _, _}:
      i

def calibration.targets(c: Calibration) -> Values:
  match c:
    case Calibration{_, t, _}:
      t

def calibration.sigma(c: Calibration) -> Values:
  match c:
    case Calibration{_, _, s}:
      s

# Building replies
# ----------------

def out(name: String, xs: List<&2, F32>) -> Output:
  Output{name, xs}

# One output: {"name": xs}.
def output(name: String, xs: List<&2, F32>) -> Reply:
  Outputs{[Output{name, xs}], [], None{}}

# Several outputs.
def answer(values: List<&2, Output>) -> Reply:
  Outputs{values, [], None{}}

# Outputs with the theory's own 1-sigma and the number of parameters it fitted to the calibration data.
def answer_with(values: List<&2, Output>, sigma: List<&2, Output>, fitted: U32) -> Reply:
  Outputs{values, sigma, Some{fitted}}

def abstain(reason: String) -> Reply:
  Abstain{reason}

def error(message: String) -> Reply:
  Error{message}

# Lists of numbers
# ----------------

# f applied to every element (Base's List.map takes and gives single-use lists; these are reusable).
def map(~f: F32 -> F32, xs: List<&2, F32>) -> List<&2, F32>:
  match xs:
    case Nil{}:
      []
    case Con{h, t}:
      f(h) <> map(~f, t)

# f applied element by element to two lists (to the shorter's length).
def map2(~f: F32 -> F32 -> F32, xs: List<&2, F32>, ys: List<&2, F32>) -> List<&2, F32>:
  match xs ys:
    case Con{x, xt} Con{y, yt}:
      f(x, y) <> map2(~f, xt, yt)
    case _ _:
      []

def plain(xs: List<&2, F32>) -> List<F32>:
  match xs:
    case Nil{}:
      []
    case Con{h, t}:
      h <> plain(t)

def shared(xs: List<F32>) -> List<&2, F32>:
  match xs:
    case Nil{}:
      []
    case Con{+h, t}:
      h <> shared(t)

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

# Requests from JSON, replies to JSON
# ------------------------------------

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

def numbers.go(xs: List<&2, F32>) -> List<&2, Json>:
  match xs:
    case Nil{}:
      []
    case Con{h, t}:
      number(h) <> numbers.go(t)

def texts.go(xs: List<&2, String>) -> List<&2, Json>:
  match xs:
    case Nil{}:
      []
    case Con{h, t}:
      JNum{h} <> texts.go(t)

def output.field(o: Output) -> Field:
  match o:
    case Output{name, xs}:
      Field{name, JArr{numbers.go(xs)}}
    case OutputText{name, xs}:
      Field{name, JArr{texts.go(xs)}}

def output.fields(os: List<&2, Output>) -> List<&2, Field>:
  match os:
    case Nil{}:
      []
    case Con{h, t}:
      output.field(h) <> output.fields(t)

def reply.sigma(sigma: List<&2, Output>) -> List<&2, Field>:
  match sigma:
    case Nil{}:
      []
    case _:
      [Field{"sigma", JObj{output.fields(sigma)}}]

def reply.fitted(fitted: Maybe<&2, U32>) -> List<&2, Field>:
  match fitted:
    case None{}:
      []
    case Some{k}:
      [Field{"fitted", JNum{U32.show(k)}}]

# The reply message for request id 'id'.
def reply.json(id: String, r: Reply) -> Json:
  match r:
    case Outputs{values, sigma, fitted}:
      JObj{Field{"id", JStr{id}} <> Field{"outputs", JObj{output.fields(values)}}
        <> List.append(&2, Field, reply.sigma(sigma), reply.fitted(fitted))}
    case Abstain{why}:
      JObj{[Field{"id", JStr{id}}, Field{"abstain", JStr{why}}]}
    case Error{why}:
      JObj{[Field{"id", JStr{id}}, Field{"error", JStr{why}}]}

def values(j: Json) -> Values:
  match j:
    case JObj{fields}:
      Values{fields}
    case _:
      Values{[]}

def spec.count(j: Json) -> Nat:
  match j:
    case JNum{text}:
      F32.to_nat(Maybe.default(&2, F32, F32.read(text), 1.0))
    case _:
      1n

def spec.of(f: Field) -> OutputSpec:
  match f:
    case Field{name, +j}:
      OutputSpec{name, text(get(j, "unit")), spec.count(get(j, "n"))}

def specs.go(fields: List<&2, Field>) -> List<&2, OutputSpec>:
  match fields:
    case Nil{}:
      []
    case Con{h, t}:
      spec.of(h) <> specs.go(t)

def specs(j: Json) -> List<&2, OutputSpec>:
  match j:
    case JObj{fields}:
      specs.go(fields)
    case _:
      []

def calibration.of(j: Json) -> Maybe<&2, Calibration>:
  match j:
    case JObj{+fields}:
      Some{Calibration{values(get(JObj{fields}, "inputs")), values(get(JObj{fields}, "targets")),
        values(get(JObj{fields}, "sigma"))}}
    case _:
      None{}

def request.of(+message: Json) -> Request:
  Request{text(get(message, "id")), text(get(message, "observable")), values(get(message, "inputs")),
    specs(get(message, "outputs")), calibration.of(get(message, "calibration"))}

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
  SHello{hello: Hello}
  SPredict{request: Request}

def step.is(+message: Json, hello: Bool, predict: Bool, bye: Bool) -> Step:
  match hello predict bye:
    case True{} _ _:
      SHello{Hello{values(get(message, "constants")), values(get(message, "parameters"))}}
    case False{} True{} _:
      SPredict{request.of(message)}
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

@unsafe def step.line(+line: String, eof: Bool, whole: Bool) -> Step:
  match eof whole:
    case True{} _:
      SEnd{}
    case False{} False{}:
      SMore{line}
    case False{} True{}:
      step.blank(String.is_empty(String.trim(line)), line)

def request.id(r: Request) -> String:
  match r:
    case Request{id, _, _, _, _}:
      id

# Where the loop is: about to read (with the start of a line too long for one read), or holding what was read.
type Loop is Type:
  LRead{hello: Hello, file: File, head: String}
  LGot{hello: Hello, head: String, got: File & Result<&1, &1, U32 & String, String>}
  LStep{hello: Hello, file: File, step: Step}

@unsafe def serve.go(~handle: @+hello:Hello -> @+request:Request -> Reply, at: Loop) -> IO(Unit):
  match at:
    case LRead{hello, f, head}:
      IO.bind(File & Result<&1, &1, U32 & String, String>, Unit, File.read_line(f, line.max()),
        got => serve.go(~handle, LGot{hello, head, got}))
    case LGot{hello, head, (f, Fail{_})}:
      File.close(f)
    case LGot{hello, head, (f, Done{+piece})}:
      serve.go(~handle, LStep{hello, f, step.line(head ++ piece, String.is_empty(piece), String.ends_with(piece, "\n"))})
    case LStep{hello, f, SEnd{}}:
      File.close(f)
    case LStep{hello, f, SMore{head}}:
      serve.go(~handle, LRead{hello, f, head})
    case LStep{hello, f, SSkip{}}:
      serve.go(~handle, LRead{hello, f, ""})
    case LStep{hello, f, SBad{}}:
      do IO<Unit>:
        IO.print_err("pe.bend: a line that is not JSON was ignored")
        serve.go(~handle, LRead{hello, f, ""})
    case LStep{_, f, SHello{hello}}:
      do IO<Unit>:
        IO.print("{\"type\":\"ready\"}")
        serve.go(~handle, LRead{hello, f, ""})
    case LStep{+hello, f, SPredict{+request}}:
      do IO<Unit>:
        IO.print(show(reply.json(request.id(request), handle(hello, request))))
        serve.go(~handle, LRead{hello, f, ""})

# Runs the protocol on standard input and output: ready after hello, then handle(hello, request) for every predict,
# until bye or the end of the input.
@unsafe def serve(~handle: @+hello:Hello -> @+request:Request -> Reply) -> IO(Unit):
  do IO<Unit>:
    f : File <- IO.try(File, File.open("/dev/stdin", "r"))
    serve.go(~handle, LRead{Hello{Values{[]}, Values{[]}}, f, ""})
