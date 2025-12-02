# Generated from /Users/riski/dev/personal/timo/qviz/backend/app/parsers/openqasm2/grammar/OpenQASM2.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,39,304,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,1,0,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1,
        1,1,1,5,1,45,8,1,10,1,12,1,48,9,1,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,
        2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,
        2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,
        2,1,2,3,2,91,8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,
        1,3,1,3,3,3,107,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,
        1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,129,8,4,1,5,1,5,1,5,1,5,
        1,5,1,5,3,5,137,8,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,5,5,146,8,5,10,5,
        12,5,149,9,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,6,162,
        8,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,
        1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,
        194,8,7,1,8,1,8,3,8,198,8,8,1,9,1,9,1,9,1,9,1,9,1,9,5,9,206,8,9,
        10,9,12,9,209,9,9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,
        10,1,10,1,10,1,10,3,10,224,8,10,1,10,1,10,1,10,1,10,1,10,1,10,1,
        10,1,10,1,10,1,10,5,10,236,8,10,10,10,12,10,239,9,10,1,11,1,11,1,
        11,1,11,1,11,1,11,3,11,247,8,11,1,12,1,12,1,12,1,12,1,12,1,12,5,
        12,255,8,12,10,12,12,12,258,9,12,1,13,1,13,1,13,1,13,1,13,1,13,1,
        13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,3,13,276,8,13,1,
        13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,
        13,1,13,5,13,293,8,13,10,13,12,13,296,9,13,1,14,1,14,1,15,1,15,1,
        16,1,16,1,16,0,6,2,10,18,20,24,26,17,0,2,4,6,8,10,12,14,16,18,20,
        22,24,26,28,30,32,0,1,1,0,12,17,325,0,34,1,0,0,0,2,39,1,0,0,0,4,
        90,1,0,0,0,6,106,1,0,0,0,8,128,1,0,0,0,10,136,1,0,0,0,12,161,1,0,
        0,0,14,193,1,0,0,0,16,197,1,0,0,0,18,199,1,0,0,0,20,223,1,0,0,0,
        22,246,1,0,0,0,24,248,1,0,0,0,26,275,1,0,0,0,28,297,1,0,0,0,30,299,
        1,0,0,0,32,301,1,0,0,0,34,35,5,1,0,0,35,36,5,34,0,0,36,37,5,32,0,
        0,37,38,3,2,1,0,38,1,1,0,0,0,39,40,6,1,-1,0,40,41,3,4,2,0,41,46,
        1,0,0,0,42,43,10,1,0,0,43,45,3,4,2,0,44,42,1,0,0,0,45,48,1,0,0,0,
        46,44,1,0,0,0,46,47,1,0,0,0,47,3,1,0,0,0,48,46,1,0,0,0,49,91,3,6,
        3,0,50,51,3,8,4,0,51,52,3,10,5,0,52,53,5,31,0,0,53,91,1,0,0,0,54,
        55,3,8,4,0,55,56,5,31,0,0,56,91,1,0,0,0,57,58,5,9,0,0,58,59,3,30,
        15,0,59,60,3,18,9,0,60,61,5,32,0,0,61,91,1,0,0,0,62,63,5,9,0,0,63,
        64,3,30,15,0,64,65,5,26,0,0,65,66,5,27,0,0,66,67,3,18,9,0,67,68,
        5,32,0,0,68,91,1,0,0,0,69,70,5,9,0,0,70,71,3,30,15,0,71,72,5,26,
        0,0,72,73,3,18,9,0,73,74,5,27,0,0,74,75,3,18,9,0,75,76,5,32,0,0,
        76,91,1,0,0,0,77,91,3,12,6,0,78,79,5,8,0,0,79,80,5,26,0,0,80,81,
        3,30,15,0,81,82,5,20,0,0,82,83,3,32,16,0,83,84,5,27,0,0,84,85,3,
        12,6,0,85,91,1,0,0,0,86,87,5,7,0,0,87,88,3,16,8,0,88,89,5,32,0,0,
        89,91,1,0,0,0,90,49,1,0,0,0,90,50,1,0,0,0,90,54,1,0,0,0,90,57,1,
        0,0,0,90,62,1,0,0,0,90,69,1,0,0,0,90,77,1,0,0,0,90,78,1,0,0,0,90,
        86,1,0,0,0,91,5,1,0,0,0,92,93,5,2,0,0,93,94,3,30,15,0,94,95,5,28,
        0,0,95,96,3,32,16,0,96,97,5,29,0,0,97,98,5,32,0,0,98,107,1,0,0,0,
        99,100,5,3,0,0,100,101,3,30,15,0,101,102,5,28,0,0,102,103,3,32,16,
        0,103,104,5,29,0,0,104,105,5,32,0,0,105,107,1,0,0,0,106,92,1,0,0,
        0,106,99,1,0,0,0,107,7,1,0,0,0,108,109,5,4,0,0,109,110,3,30,15,0,
        110,111,3,18,9,0,111,112,5,30,0,0,112,129,1,0,0,0,113,114,5,4,0,
        0,114,115,3,30,15,0,115,116,5,26,0,0,116,117,5,27,0,0,117,118,3,
        18,9,0,118,119,5,30,0,0,119,129,1,0,0,0,120,121,5,4,0,0,121,122,
        3,30,15,0,122,123,5,26,0,0,123,124,3,18,9,0,124,125,5,27,0,0,125,
        126,3,18,9,0,126,127,5,30,0,0,127,129,1,0,0,0,128,108,1,0,0,0,128,
        113,1,0,0,0,128,120,1,0,0,0,129,9,1,0,0,0,130,131,6,5,-1,0,131,137,
        3,14,7,0,132,133,5,7,0,0,133,134,3,18,9,0,134,135,5,32,0,0,135,137,
        1,0,0,0,136,130,1,0,0,0,136,132,1,0,0,0,137,147,1,0,0,0,138,139,
        10,2,0,0,139,146,3,14,7,0,140,141,10,1,0,0,141,142,5,7,0,0,142,143,
        3,18,9,0,143,144,5,32,0,0,144,146,1,0,0,0,145,138,1,0,0,0,145,140,
        1,0,0,0,146,149,1,0,0,0,147,145,1,0,0,0,147,148,1,0,0,0,148,11,1,
        0,0,0,149,147,1,0,0,0,150,162,3,14,7,0,151,152,5,5,0,0,152,153,3,
        22,11,0,153,154,5,19,0,0,154,155,3,22,11,0,155,156,5,32,0,0,156,
        162,1,0,0,0,157,158,5,6,0,0,158,159,3,22,11,0,159,160,5,32,0,0,160,
        162,1,0,0,0,161,150,1,0,0,0,161,151,1,0,0,0,161,157,1,0,0,0,162,
        13,1,0,0,0,163,164,5,10,0,0,164,165,5,26,0,0,165,166,3,24,12,0,166,
        167,5,27,0,0,167,168,3,22,11,0,168,169,5,32,0,0,169,194,1,0,0,0,
        170,171,5,11,0,0,171,172,3,22,11,0,172,173,5,33,0,0,173,174,3,22,
        11,0,174,175,5,32,0,0,175,194,1,0,0,0,176,177,3,30,15,0,177,178,
        3,16,8,0,178,179,5,32,0,0,179,194,1,0,0,0,180,181,3,30,15,0,181,
        182,5,26,0,0,182,183,5,27,0,0,183,184,3,16,8,0,184,185,5,32,0,0,
        185,194,1,0,0,0,186,187,3,30,15,0,187,188,5,26,0,0,188,189,3,24,
        12,0,189,190,5,27,0,0,190,191,3,16,8,0,191,192,5,32,0,0,192,194,
        1,0,0,0,193,163,1,0,0,0,193,170,1,0,0,0,193,176,1,0,0,0,193,180,
        1,0,0,0,193,186,1,0,0,0,194,15,1,0,0,0,195,198,3,18,9,0,196,198,
        3,20,10,0,197,195,1,0,0,0,197,196,1,0,0,0,198,17,1,0,0,0,199,200,
        6,9,-1,0,200,201,3,30,15,0,201,207,1,0,0,0,202,203,10,1,0,0,203,
        204,5,33,0,0,204,206,3,30,15,0,205,202,1,0,0,0,206,209,1,0,0,0,207,
        205,1,0,0,0,207,208,1,0,0,0,208,19,1,0,0,0,209,207,1,0,0,0,210,211,
        6,10,-1,0,211,212,3,30,15,0,212,213,5,28,0,0,213,214,3,32,16,0,214,
        215,5,29,0,0,215,224,1,0,0,0,216,217,3,18,9,0,217,218,5,33,0,0,218,
        219,3,30,15,0,219,220,5,28,0,0,220,221,3,32,16,0,221,222,5,29,0,
        0,222,224,1,0,0,0,223,210,1,0,0,0,223,216,1,0,0,0,224,237,1,0,0,
        0,225,226,10,3,0,0,226,227,5,33,0,0,227,236,3,30,15,0,228,229,10,
        2,0,0,229,230,5,33,0,0,230,231,3,30,15,0,231,232,5,28,0,0,232,233,
        3,32,16,0,233,234,5,29,0,0,234,236,1,0,0,0,235,225,1,0,0,0,235,228,
        1,0,0,0,236,239,1,0,0,0,237,235,1,0,0,0,237,238,1,0,0,0,238,21,1,
        0,0,0,239,237,1,0,0,0,240,247,3,30,15,0,241,242,3,30,15,0,242,243,
        5,28,0,0,243,244,3,32,16,0,244,245,5,29,0,0,245,247,1,0,0,0,246,
        240,1,0,0,0,246,241,1,0,0,0,247,23,1,0,0,0,248,249,6,12,-1,0,249,
        250,3,26,13,0,250,256,1,0,0,0,251,252,10,1,0,0,252,253,5,33,0,0,
        253,255,3,26,13,0,254,251,1,0,0,0,255,258,1,0,0,0,256,254,1,0,0,
        0,256,257,1,0,0,0,257,25,1,0,0,0,258,256,1,0,0,0,259,260,6,13,-1,
        0,260,276,5,34,0,0,261,276,3,32,16,0,262,276,5,18,0,0,263,276,3,
        30,15,0,264,265,5,22,0,0,265,276,3,26,13,4,266,267,5,26,0,0,267,
        268,3,26,13,0,268,269,5,27,0,0,269,276,1,0,0,0,270,271,3,28,14,0,
        271,272,5,26,0,0,272,273,3,26,13,0,273,274,5,27,0,0,274,276,1,0,
        0,0,275,259,1,0,0,0,275,261,1,0,0,0,275,262,1,0,0,0,275,263,1,0,
        0,0,275,264,1,0,0,0,275,266,1,0,0,0,275,270,1,0,0,0,276,294,1,0,
        0,0,277,278,10,8,0,0,278,279,5,21,0,0,279,293,3,26,13,9,280,281,
        10,7,0,0,281,282,5,22,0,0,282,293,3,26,13,8,283,284,10,6,0,0,284,
        285,5,23,0,0,285,293,3,26,13,7,286,287,10,5,0,0,287,288,5,24,0,0,
        288,293,3,26,13,6,289,290,10,3,0,0,290,291,5,25,0,0,291,293,3,26,
        13,4,292,277,1,0,0,0,292,280,1,0,0,0,292,283,1,0,0,0,292,286,1,0,
        0,0,292,289,1,0,0,0,293,296,1,0,0,0,294,292,1,0,0,0,294,295,1,0,
        0,0,295,27,1,0,0,0,296,294,1,0,0,0,297,298,7,0,0,0,298,29,1,0,0,
        0,299,300,5,36,0,0,300,31,1,0,0,0,301,302,5,35,0,0,302,33,1,0,0,
        0,19,46,90,106,128,136,145,147,161,193,197,207,223,235,237,246,256,
        275,292,294
    ]

class OpenQASM2Parser ( Parser ):

    grammarFileName = "OpenQASM2.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'OPENQASM'", "'qreg'", "'creg'", "'gate'", 
                     "'measure'", "'reset'", "'barrier'", "'if'", "'opaque'", 
                     "'U'", "'CX'", "'sin'", "'cos'", "'tan'", "'exp'", 
                     "'ln'", "'sqrt'", "'pi'", "'->'", "'=='", "'+'", "'-'", 
                     "'*'", "'/'", "'^'", "'('", "')'", "'['", "']'", "'{'", 
                     "'}'", "';'", "','" ]

    symbolicNames = [ "<INVALID>", "OPENQASM", "QREG", "CREG", "GATE", "MEASURE", 
                      "RESET", "BARRIER", "IF", "OPAQUE", "U", "CX", "SIN", 
                      "COS", "TAN", "EXP", "LN", "SQRT", "PI", "ARROW", 
                      "EQEQ", "PLUS", "MINUS", "TIMES", "DIVIDE", "POWER", 
                      "LPAREN", "RPAREN", "LBRACKET", "RBRACKET", "LBRACE", 
                      "RBRACE", "SEMI", "COMMA", "REAL", "NNINTEGER", "ID", 
                      "WS", "LINE_COMMENT", "BLOCK_COMMENT" ]

    RULE_mainprogram = 0
    RULE_program = 1
    RULE_statement = 2
    RULE_decl = 3
    RULE_gatedecl = 4
    RULE_goplist = 5
    RULE_qop = 6
    RULE_uop = 7
    RULE_anylist = 8
    RULE_idlist = 9
    RULE_mixedlist = 10
    RULE_argument = 11
    RULE_explist = 12
    RULE_exp = 13
    RULE_unaryop = 14
    RULE_id = 15
    RULE_nninteger = 16

    ruleNames =  [ "mainprogram", "program", "statement", "decl", "gatedecl", 
                   "goplist", "qop", "uop", "anylist", "idlist", "mixedlist", 
                   "argument", "explist", "exp", "unaryop", "id", "nninteger" ]

    EOF = Token.EOF
    OPENQASM=1
    QREG=2
    CREG=3
    GATE=4
    MEASURE=5
    RESET=6
    BARRIER=7
    IF=8
    OPAQUE=9
    U=10
    CX=11
    SIN=12
    COS=13
    TAN=14
    EXP=15
    LN=16
    SQRT=17
    PI=18
    ARROW=19
    EQEQ=20
    PLUS=21
    MINUS=22
    TIMES=23
    DIVIDE=24
    POWER=25
    LPAREN=26
    RPAREN=27
    LBRACKET=28
    RBRACKET=29
    LBRACE=30
    RBRACE=31
    SEMI=32
    COMMA=33
    REAL=34
    NNINTEGER=35
    ID=36
    WS=37
    LINE_COMMENT=38
    BLOCK_COMMENT=39

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class MainprogramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPENQASM(self):
            return self.getToken(OpenQASM2Parser.OPENQASM, 0)

        def REAL(self):
            return self.getToken(OpenQASM2Parser.REAL, 0)

        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def program(self):
            return self.getTypedRuleContext(OpenQASM2Parser.ProgramContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_mainprogram

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMainprogram" ):
                return visitor.visitMainprogram(self)
            else:
                return visitor.visitChildren(self)




    def mainprogram(self):

        localctx = OpenQASM2Parser.MainprogramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_mainprogram)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 34
            self.match(OpenQASM2Parser.OPENQASM)
            self.state = 35
            self.match(OpenQASM2Parser.REAL)
            self.state = 36
            self.match(OpenQASM2Parser.SEMI)
            self.state = 37
            self.program(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self):
            return self.getTypedRuleContext(OpenQASM2Parser.StatementContext,0)


        def program(self):
            return self.getTypedRuleContext(OpenQASM2Parser.ProgramContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_program

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)



    def program(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.ProgramContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 2
        self.enterRecursionRule(localctx, 2, self.RULE_program, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.statement()
            self._ctx.stop = self._input.LT(-1)
            self.state = 46
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,0,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OpenQASM2Parser.ProgramContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_program)
                    self.state = 42
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 43
                    self.statement() 
                self.state = 48
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,0,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def decl(self):
            return self.getTypedRuleContext(OpenQASM2Parser.DeclContext,0)


        def gatedecl(self):
            return self.getTypedRuleContext(OpenQASM2Parser.GatedeclContext,0)


        def goplist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.GoplistContext,0)


        def RBRACE(self):
            return self.getToken(OpenQASM2Parser.RBRACE, 0)

        def OPAQUE(self):
            return self.getToken(OpenQASM2Parser.OPAQUE, 0)

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def idlist(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OpenQASM2Parser.IdlistContext)
            else:
                return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,i)


        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def LPAREN(self):
            return self.getToken(OpenQASM2Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(OpenQASM2Parser.RPAREN, 0)

        def qop(self):
            return self.getTypedRuleContext(OpenQASM2Parser.QopContext,0)


        def IF(self):
            return self.getToken(OpenQASM2Parser.IF, 0)

        def EQEQ(self):
            return self.getToken(OpenQASM2Parser.EQEQ, 0)

        def nninteger(self):
            return self.getTypedRuleContext(OpenQASM2Parser.NnintegerContext,0)


        def BARRIER(self):
            return self.getToken(OpenQASM2Parser.BARRIER, 0)

        def anylist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.AnylistContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = OpenQASM2Parser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_statement)
        try:
            self.state = 90
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 49
                self.decl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 50
                self.gatedecl()
                self.state = 51
                self.goplist(0)
                self.state = 52
                self.match(OpenQASM2Parser.RBRACE)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 54
                self.gatedecl()
                self.state = 55
                self.match(OpenQASM2Parser.RBRACE)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 57
                self.match(OpenQASM2Parser.OPAQUE)
                self.state = 58
                self.id_()
                self.state = 59
                self.idlist(0)
                self.state = 60
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 62
                self.match(OpenQASM2Parser.OPAQUE)
                self.state = 63
                self.id_()
                self.state = 64
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 65
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 66
                self.idlist(0)
                self.state = 67
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 69
                self.match(OpenQASM2Parser.OPAQUE)
                self.state = 70
                self.id_()
                self.state = 71
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 72
                self.idlist(0)
                self.state = 73
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 74
                self.idlist(0)
                self.state = 75
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 77
                self.qop()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 78
                self.match(OpenQASM2Parser.IF)
                self.state = 79
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 80
                self.id_()
                self.state = 81
                self.match(OpenQASM2Parser.EQEQ)
                self.state = 82
                self.nninteger()
                self.state = 83
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 84
                self.qop()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 86
                self.match(OpenQASM2Parser.BARRIER)
                self.state = 87
                self.anylist()
                self.state = 88
                self.match(OpenQASM2Parser.SEMI)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def QREG(self):
            return self.getToken(OpenQASM2Parser.QREG, 0)

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def LBRACKET(self):
            return self.getToken(OpenQASM2Parser.LBRACKET, 0)

        def nninteger(self):
            return self.getTypedRuleContext(OpenQASM2Parser.NnintegerContext,0)


        def RBRACKET(self):
            return self.getToken(OpenQASM2Parser.RBRACKET, 0)

        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def CREG(self):
            return self.getToken(OpenQASM2Parser.CREG, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_decl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDecl" ):
                return visitor.visitDecl(self)
            else:
                return visitor.visitChildren(self)




    def decl(self):

        localctx = OpenQASM2Parser.DeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_decl)
        try:
            self.state = 106
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 92
                self.match(OpenQASM2Parser.QREG)
                self.state = 93
                self.id_()
                self.state = 94
                self.match(OpenQASM2Parser.LBRACKET)
                self.state = 95
                self.nninteger()
                self.state = 96
                self.match(OpenQASM2Parser.RBRACKET)
                self.state = 97
                self.match(OpenQASM2Parser.SEMI)
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 99
                self.match(OpenQASM2Parser.CREG)
                self.state = 100
                self.id_()
                self.state = 101
                self.match(OpenQASM2Parser.LBRACKET)
                self.state = 102
                self.nninteger()
                self.state = 103
                self.match(OpenQASM2Parser.RBRACKET)
                self.state = 104
                self.match(OpenQASM2Parser.SEMI)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GatedeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GATE(self):
            return self.getToken(OpenQASM2Parser.GATE, 0)

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def idlist(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OpenQASM2Parser.IdlistContext)
            else:
                return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,i)


        def LBRACE(self):
            return self.getToken(OpenQASM2Parser.LBRACE, 0)

        def LPAREN(self):
            return self.getToken(OpenQASM2Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(OpenQASM2Parser.RPAREN, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_gatedecl

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGatedecl" ):
                return visitor.visitGatedecl(self)
            else:
                return visitor.visitChildren(self)




    def gatedecl(self):

        localctx = OpenQASM2Parser.GatedeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_gatedecl)
        try:
            self.state = 128
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 108
                self.match(OpenQASM2Parser.GATE)
                self.state = 109
                self.id_()
                self.state = 110
                self.idlist(0)
                self.state = 111
                self.match(OpenQASM2Parser.LBRACE)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 113
                self.match(OpenQASM2Parser.GATE)
                self.state = 114
                self.id_()
                self.state = 115
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 116
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 117
                self.idlist(0)
                self.state = 118
                self.match(OpenQASM2Parser.LBRACE)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 120
                self.match(OpenQASM2Parser.GATE)
                self.state = 121
                self.id_()
                self.state = 122
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 123
                self.idlist(0)
                self.state = 124
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 125
                self.idlist(0)
                self.state = 126
                self.match(OpenQASM2Parser.LBRACE)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GoplistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def uop(self):
            return self.getTypedRuleContext(OpenQASM2Parser.UopContext,0)


        def BARRIER(self):
            return self.getToken(OpenQASM2Parser.BARRIER, 0)

        def idlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,0)


        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def goplist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.GoplistContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_goplist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGoplist" ):
                return visitor.visitGoplist(self)
            else:
                return visitor.visitChildren(self)



    def goplist(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.GoplistContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 10
        self.enterRecursionRule(localctx, 10, self.RULE_goplist, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 136
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10, 11, 36]:
                self.state = 131
                self.uop()
                pass
            elif token in [7]:
                self.state = 132
                self.match(OpenQASM2Parser.BARRIER)
                self.state = 133
                self.idlist(0)
                self.state = 134
                self.match(OpenQASM2Parser.SEMI)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 147
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 145
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
                    if la_ == 1:
                        localctx = OpenQASM2Parser.GoplistContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_goplist)
                        self.state = 138
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 139
                        self.uop()
                        pass

                    elif la_ == 2:
                        localctx = OpenQASM2Parser.GoplistContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_goplist)
                        self.state = 140
                        if not self.precpred(self._ctx, 1):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                        self.state = 141
                        self.match(OpenQASM2Parser.BARRIER)
                        self.state = 142
                        self.idlist(0)
                        self.state = 143
                        self.match(OpenQASM2Parser.SEMI)
                        pass

             
                self.state = 149
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class QopContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def uop(self):
            return self.getTypedRuleContext(OpenQASM2Parser.UopContext,0)


        def MEASURE(self):
            return self.getToken(OpenQASM2Parser.MEASURE, 0)

        def argument(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OpenQASM2Parser.ArgumentContext)
            else:
                return self.getTypedRuleContext(OpenQASM2Parser.ArgumentContext,i)


        def ARROW(self):
            return self.getToken(OpenQASM2Parser.ARROW, 0)

        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def RESET(self):
            return self.getToken(OpenQASM2Parser.RESET, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_qop

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitQop" ):
                return visitor.visitQop(self)
            else:
                return visitor.visitChildren(self)




    def qop(self):

        localctx = OpenQASM2Parser.QopContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_qop)
        try:
            self.state = 161
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [10, 11, 36]:
                self.enterOuterAlt(localctx, 1)
                self.state = 150
                self.uop()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 151
                self.match(OpenQASM2Parser.MEASURE)
                self.state = 152
                self.argument()
                self.state = 153
                self.match(OpenQASM2Parser.ARROW)
                self.state = 154
                self.argument()
                self.state = 155
                self.match(OpenQASM2Parser.SEMI)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 157
                self.match(OpenQASM2Parser.RESET)
                self.state = 158
                self.argument()
                self.state = 159
                self.match(OpenQASM2Parser.SEMI)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UopContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def U(self):
            return self.getToken(OpenQASM2Parser.U, 0)

        def LPAREN(self):
            return self.getToken(OpenQASM2Parser.LPAREN, 0)

        def explist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.ExplistContext,0)


        def RPAREN(self):
            return self.getToken(OpenQASM2Parser.RPAREN, 0)

        def argument(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OpenQASM2Parser.ArgumentContext)
            else:
                return self.getTypedRuleContext(OpenQASM2Parser.ArgumentContext,i)


        def SEMI(self):
            return self.getToken(OpenQASM2Parser.SEMI, 0)

        def CX(self):
            return self.getToken(OpenQASM2Parser.CX, 0)

        def COMMA(self):
            return self.getToken(OpenQASM2Parser.COMMA, 0)

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def anylist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.AnylistContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_uop

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUop" ):
                return visitor.visitUop(self)
            else:
                return visitor.visitChildren(self)




    def uop(self):

        localctx = OpenQASM2Parser.UopContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_uop)
        try:
            self.state = 193
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 163
                self.match(OpenQASM2Parser.U)
                self.state = 164
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 165
                self.explist(0)
                self.state = 166
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 167
                self.argument()
                self.state = 168
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 170
                self.match(OpenQASM2Parser.CX)
                self.state = 171
                self.argument()
                self.state = 172
                self.match(OpenQASM2Parser.COMMA)
                self.state = 173
                self.argument()
                self.state = 174
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 176
                self.id_()
                self.state = 177
                self.anylist()
                self.state = 178
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 180
                self.id_()
                self.state = 181
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 182
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 183
                self.anylist()
                self.state = 184
                self.match(OpenQASM2Parser.SEMI)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 186
                self.id_()
                self.state = 187
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 188
                self.explist(0)
                self.state = 189
                self.match(OpenQASM2Parser.RPAREN)
                self.state = 190
                self.anylist()
                self.state = 191
                self.match(OpenQASM2Parser.SEMI)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AnylistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def idlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,0)


        def mixedlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.MixedlistContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_anylist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAnylist" ):
                return visitor.visitAnylist(self)
            else:
                return visitor.visitChildren(self)




    def anylist(self):

        localctx = OpenQASM2Parser.AnylistContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_anylist)
        try:
            self.state = 197
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 195
                self.idlist(0)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 196
                self.mixedlist(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdlistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def idlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,0)


        def COMMA(self):
            return self.getToken(OpenQASM2Parser.COMMA, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_idlist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdlist" ):
                return visitor.visitIdlist(self)
            else:
                return visitor.visitChildren(self)



    def idlist(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.IdlistContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 18
        self.enterRecursionRule(localctx, 18, self.RULE_idlist, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 200
            self.id_()
            self._ctx.stop = self._input.LT(-1)
            self.state = 207
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,10,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OpenQASM2Parser.IdlistContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_idlist)
                    self.state = 202
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 203
                    self.match(OpenQASM2Parser.COMMA)
                    self.state = 204
                    self.id_() 
                self.state = 209
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,10,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class MixedlistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def LBRACKET(self):
            return self.getToken(OpenQASM2Parser.LBRACKET, 0)

        def nninteger(self):
            return self.getTypedRuleContext(OpenQASM2Parser.NnintegerContext,0)


        def RBRACKET(self):
            return self.getToken(OpenQASM2Parser.RBRACKET, 0)

        def idlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdlistContext,0)


        def COMMA(self):
            return self.getToken(OpenQASM2Parser.COMMA, 0)

        def mixedlist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.MixedlistContext,0)


        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_mixedlist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMixedlist" ):
                return visitor.visitMixedlist(self)
            else:
                return visitor.visitChildren(self)



    def mixedlist(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.MixedlistContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 20
        self.enterRecursionRule(localctx, 20, self.RULE_mixedlist, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 223
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.state = 211
                self.id_()
                self.state = 212
                self.match(OpenQASM2Parser.LBRACKET)
                self.state = 213
                self.nninteger()
                self.state = 214
                self.match(OpenQASM2Parser.RBRACKET)
                pass

            elif la_ == 2:
                self.state = 216
                self.idlist(0)
                self.state = 217
                self.match(OpenQASM2Parser.COMMA)
                self.state = 218
                self.id_()
                self.state = 219
                self.match(OpenQASM2Parser.LBRACKET)
                self.state = 220
                self.nninteger()
                self.state = 221
                self.match(OpenQASM2Parser.RBRACKET)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 237
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,13,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 235
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
                    if la_ == 1:
                        localctx = OpenQASM2Parser.MixedlistContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_mixedlist)
                        self.state = 225
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 226
                        self.match(OpenQASM2Parser.COMMA)
                        self.state = 227
                        self.id_()
                        pass

                    elif la_ == 2:
                        localctx = OpenQASM2Parser.MixedlistContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_mixedlist)
                        self.state = 228
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 229
                        self.match(OpenQASM2Parser.COMMA)
                        self.state = 230
                        self.id_()
                        self.state = 231
                        self.match(OpenQASM2Parser.LBRACKET)
                        self.state = 232
                        self.nninteger()
                        self.state = 233
                        self.match(OpenQASM2Parser.RBRACKET)
                        pass

             
                self.state = 239
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,13,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ArgumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def LBRACKET(self):
            return self.getToken(OpenQASM2Parser.LBRACKET, 0)

        def nninteger(self):
            return self.getTypedRuleContext(OpenQASM2Parser.NnintegerContext,0)


        def RBRACKET(self):
            return self.getToken(OpenQASM2Parser.RBRACKET, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_argument

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgument" ):
                return visitor.visitArgument(self)
            else:
                return visitor.visitChildren(self)




    def argument(self):

        localctx = OpenQASM2Parser.ArgumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_argument)
        try:
            self.state = 246
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,14,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 240
                self.id_()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 241
                self.id_()
                self.state = 242
                self.match(OpenQASM2Parser.LBRACKET)
                self.state = 243
                self.nninteger()
                self.state = 244
                self.match(OpenQASM2Parser.RBRACKET)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExplistContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def exp(self):
            return self.getTypedRuleContext(OpenQASM2Parser.ExpContext,0)


        def explist(self):
            return self.getTypedRuleContext(OpenQASM2Parser.ExplistContext,0)


        def COMMA(self):
            return self.getToken(OpenQASM2Parser.COMMA, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_explist

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExplist" ):
                return visitor.visitExplist(self)
            else:
                return visitor.visitChildren(self)



    def explist(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.ExplistContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 24
        self.enterRecursionRule(localctx, 24, self.RULE_explist, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 249
            self.exp(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 256
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,15,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OpenQASM2Parser.ExplistContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_explist)
                    self.state = 251
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 252
                    self.match(OpenQASM2Parser.COMMA)
                    self.state = 253
                    self.exp(0) 
                self.state = 258
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,15,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def REAL(self):
            return self.getToken(OpenQASM2Parser.REAL, 0)

        def nninteger(self):
            return self.getTypedRuleContext(OpenQASM2Parser.NnintegerContext,0)


        def PI(self):
            return self.getToken(OpenQASM2Parser.PI, 0)

        def id_(self):
            return self.getTypedRuleContext(OpenQASM2Parser.IdContext,0)


        def MINUS(self):
            return self.getToken(OpenQASM2Parser.MINUS, 0)

        def exp(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OpenQASM2Parser.ExpContext)
            else:
                return self.getTypedRuleContext(OpenQASM2Parser.ExpContext,i)


        def LPAREN(self):
            return self.getToken(OpenQASM2Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(OpenQASM2Parser.RPAREN, 0)

        def unaryop(self):
            return self.getTypedRuleContext(OpenQASM2Parser.UnaryopContext,0)


        def PLUS(self):
            return self.getToken(OpenQASM2Parser.PLUS, 0)

        def TIMES(self):
            return self.getToken(OpenQASM2Parser.TIMES, 0)

        def DIVIDE(self):
            return self.getToken(OpenQASM2Parser.DIVIDE, 0)

        def POWER(self):
            return self.getToken(OpenQASM2Parser.POWER, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_exp

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExp" ):
                return visitor.visitExp(self)
            else:
                return visitor.visitChildren(self)



    def exp(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OpenQASM2Parser.ExpContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 26
        self.enterRecursionRule(localctx, 26, self.RULE_exp, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 275
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [34]:
                self.state = 260
                self.match(OpenQASM2Parser.REAL)
                pass
            elif token in [35]:
                self.state = 261
                self.nninteger()
                pass
            elif token in [18]:
                self.state = 262
                self.match(OpenQASM2Parser.PI)
                pass
            elif token in [36]:
                self.state = 263
                self.id_()
                pass
            elif token in [22]:
                self.state = 264
                self.match(OpenQASM2Parser.MINUS)
                self.state = 265
                self.exp(4)
                pass
            elif token in [26]:
                self.state = 266
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 267
                self.exp(0)
                self.state = 268
                self.match(OpenQASM2Parser.RPAREN)
                pass
            elif token in [12, 13, 14, 15, 16, 17]:
                self.state = 270
                self.unaryop()
                self.state = 271
                self.match(OpenQASM2Parser.LPAREN)
                self.state = 272
                self.exp(0)
                self.state = 273
                self.match(OpenQASM2Parser.RPAREN)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 294
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,18,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 292
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,17,self._ctx)
                    if la_ == 1:
                        localctx = OpenQASM2Parser.ExpContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exp)
                        self.state = 277
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 278
                        self.match(OpenQASM2Parser.PLUS)
                        self.state = 279
                        self.exp(9)
                        pass

                    elif la_ == 2:
                        localctx = OpenQASM2Parser.ExpContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exp)
                        self.state = 280
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 281
                        self.match(OpenQASM2Parser.MINUS)
                        self.state = 282
                        self.exp(8)
                        pass

                    elif la_ == 3:
                        localctx = OpenQASM2Parser.ExpContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exp)
                        self.state = 283
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 284
                        self.match(OpenQASM2Parser.TIMES)
                        self.state = 285
                        self.exp(7)
                        pass

                    elif la_ == 4:
                        localctx = OpenQASM2Parser.ExpContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exp)
                        self.state = 286
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 287
                        self.match(OpenQASM2Parser.DIVIDE)
                        self.state = 288
                        self.exp(6)
                        pass

                    elif la_ == 5:
                        localctx = OpenQASM2Parser.ExpContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_exp)
                        self.state = 289
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 290
                        self.match(OpenQASM2Parser.POWER)
                        self.state = 291
                        self.exp(4)
                        pass

             
                self.state = 296
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,18,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class UnaryopContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SIN(self):
            return self.getToken(OpenQASM2Parser.SIN, 0)

        def COS(self):
            return self.getToken(OpenQASM2Parser.COS, 0)

        def TAN(self):
            return self.getToken(OpenQASM2Parser.TAN, 0)

        def EXP(self):
            return self.getToken(OpenQASM2Parser.EXP, 0)

        def LN(self):
            return self.getToken(OpenQASM2Parser.LN, 0)

        def SQRT(self):
            return self.getToken(OpenQASM2Parser.SQRT, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_unaryop

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryop" ):
                return visitor.visitUnaryop(self)
            else:
                return visitor.visitChildren(self)




    def unaryop(self):

        localctx = OpenQASM2Parser.UnaryopContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_unaryop)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 297
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 258048) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OpenQASM2Parser.ID, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_id

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitId" ):
                return visitor.visitId(self)
            else:
                return visitor.visitChildren(self)




    def id_(self):

        localctx = OpenQASM2Parser.IdContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_id)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 299
            self.match(OpenQASM2Parser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NnintegerContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NNINTEGER(self):
            return self.getToken(OpenQASM2Parser.NNINTEGER, 0)

        def getRuleIndex(self):
            return OpenQASM2Parser.RULE_nninteger

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNninteger" ):
                return visitor.visitNninteger(self)
            else:
                return visitor.visitChildren(self)




    def nninteger(self):

        localctx = OpenQASM2Parser.NnintegerContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_nninteger)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 301
            self.match(OpenQASM2Parser.NNINTEGER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[1] = self.program_sempred
        self._predicates[5] = self.goplist_sempred
        self._predicates[9] = self.idlist_sempred
        self._predicates[10] = self.mixedlist_sempred
        self._predicates[12] = self.explist_sempred
        self._predicates[13] = self.exp_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def program_sempred(self, localctx:ProgramContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 1)
         

    def goplist_sempred(self, localctx:GoplistContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 1)
         

    def idlist_sempred(self, localctx:IdlistContext, predIndex:int):
            if predIndex == 3:
                return self.precpred(self._ctx, 1)
         

    def mixedlist_sempred(self, localctx:MixedlistContext, predIndex:int):
            if predIndex == 4:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 2)
         

    def explist_sempred(self, localctx:ExplistContext, predIndex:int):
            if predIndex == 6:
                return self.precpred(self._ctx, 1)
         

    def exp_sempred(self, localctx:ExpContext, predIndex:int):
            if predIndex == 7:
                return self.precpred(self._ctx, 8)
         

            if predIndex == 8:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 9:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 10:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 11:
                return self.precpred(self._ctx, 3)
         




