grammar OpenQASM2;

// Main program entry point
mainprogram
    : OPENQASM REAL SEMI program
    ;

program
    : statement
    | program statement
    ;

statement
    : decl
    | gatedecl goplist RBRACE
    | gatedecl RBRACE
    | OPAQUE id idlist SEMI
    | OPAQUE id LPAREN RPAREN idlist SEMI
    | OPAQUE id LPAREN idlist RPAREN idlist SEMI
    | qop
    | IF LPAREN id EQEQ nninteger RPAREN qop
    | BARRIER anylist SEMI
    ;

decl
    : QREG id LBRACKET nninteger RBRACKET SEMI
    | CREG id LBRACKET nninteger RBRACKET SEMI
    ;

gatedecl
    : GATE id idlist LBRACE
    | GATE id LPAREN RPAREN idlist LBRACE
    | GATE id LPAREN idlist RPAREN idlist LBRACE
    ;

goplist
    : uop
    | BARRIER idlist SEMI
    | goplist uop
    | goplist BARRIER idlist SEMI
    ;

qop
    : uop
    | MEASURE argument ARROW argument SEMI
    | RESET argument SEMI
    ;

uop
    : U LPAREN explist RPAREN argument SEMI
    | CX argument COMMA argument SEMI
    | id anylist SEMI
    | id LPAREN RPAREN anylist SEMI
    | id LPAREN explist RPAREN anylist SEMI
    ;

anylist
    : idlist
    | mixedlist
    ;

idlist
    : id
    | idlist COMMA id
    ;

mixedlist
    : id LBRACKET nninteger RBRACKET
    | mixedlist COMMA id
    | mixedlist COMMA id LBRACKET nninteger RBRACKET
    | idlist COMMA id LBRACKET nninteger RBRACKET
    ;

argument
    : id
    | id LBRACKET nninteger RBRACKET
    ;

explist
    : exp
    | explist COMMA exp
    ;

exp
    : REAL
    | nninteger
    | PI
    | id
    | exp PLUS exp
    | exp MINUS exp
    | exp TIMES exp
    | exp DIVIDE exp
    | MINUS exp
    | exp POWER exp
    | LPAREN exp RPAREN
    | unaryop LPAREN exp RPAREN
    ;

unaryop
    : SIN
    | COS
    | TAN
    | EXP
    | LN
    | SQRT
    ;

id
    : ID
    ;

nninteger
    : NNINTEGER
    ;

// Lexer rules (tokens)

// Keywords
OPENQASM : 'OPENQASM' ;
QREG : 'qreg' ;
CREG : 'creg' ;
GATE : 'gate' ;
MEASURE : 'measure' ;
RESET : 'reset' ;
BARRIER : 'barrier' ;
IF : 'if' ;
OPAQUE : 'opaque' ;

// Built-in gates
U : 'U' ;
CX : 'CX' ;

// Mathematical functions
SIN : 'sin' ;
COS : 'cos' ;
TAN : 'tan' ;
EXP : 'exp' ;
LN : 'ln' ;
SQRT : 'sqrt' ;

// Constants
PI : 'pi' ;

// Operators
ARROW : '->' ;
EQEQ : '==' ;
PLUS : '+' ;
MINUS : '-' ;
TIMES : '*' ;
DIVIDE : '/' ;
POWER : '^' ;

// Delimiters
LPAREN : '(' ;
RPAREN : ')' ;
LBRACKET : '[' ;
RBRACKET : ']' ;
LBRACE : '{' ;
RBRACE : '}' ;
SEMI : ';' ;
COMMA : ',' ;

// Literals
REAL
    : NNINTEGER '.' DIGIT+ ([eE] [+-]? DIGIT+)?
    | NNINTEGER [eE] [+-]? DIGIT+
    ;

NNINTEGER
    : [1-9] DIGIT*
    | '0'
    ;

ID
    : [a-z] [a-zA-Z0-9_]*
    ;

fragment DIGIT
    : [0-9]
    ;

// Whitespace and comments
WS
    : [ \t\r\n]+ -> skip
    ;

LINE_COMMENT
    : '//' ~[\r\n]* -> skip
    ;

BLOCK_COMMENT
    : '/*' .*? '*/' -> skip
    ;
