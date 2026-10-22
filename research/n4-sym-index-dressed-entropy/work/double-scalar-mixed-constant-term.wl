(* Exact N=4 bare constant term at a fixed rational a and c=a/b.
   Run: WolframKernel -script <this-file>
   Optional environment variable: MIXED_CT_SCALAR_A=2/3
   Default a=1/2. No numerical contour integral or pole fitting is used.
   Each stage is bounded to 180 seconds.
*)

ClearAll[a,b,x,y,z,pair,simpleResidue,checkPoleList,stage];

scalarArgument=Environment["MIXED_CT_SCALAR_A"];
a=If[
    StringQ[scalarArgument]&&StringLength[scalarArgument]>0,
    ToExpression[scalarArgument],
    1/2
];
If[!TrueQ[0<a<1]||!MatchQ[a,_Rational],
    Print["The argument must be a rational number strictly between 0 and 1."];
    Exit[1]
];

pair[v_]:=
    ((1-v)*(1-a*v/b)*(v-1)*(v-a/b))/
    ((1-a*v)*(1-b*v)*(v-a)*(v-b));

simpleResidue[f_,v_,p_]:=
    ReplaceAll[Cancel[f*(v-p)],v->p]//Factor;

checkPoleList[f_,v_,inside_]:=Module[{outside,allowed,quotient},
    outside=Map[1/#&,DeleteCases[inside,0]];
    allowed=Apply[Times,Map[v-#&,Join[inside,outside]]];
    quotient=Cancel[Denominator[f]/allowed];
    If[!FreeQ[quotient,v],
        Print["Unexpected pole or pole multiplicity in variable ",v];
        Print[Factor[Denominator[f]]];
        Exit[1]
    ]
];

stage[f_,v_,poles_]:=Module[{result},
    Print["Integrating ",v," at a=",a];
    result=TimeConstrained[
        Map[simpleResidue[f,v,#]&,poles]//Total//Factor,
        180,
        $Aborted
    ];
    If[result===$Aborted,
        Print["Stage timeout: ",v];
        Exit[2]
    ];
    result
];

first=pair[x]*pair[x/y]*pair[x/z]/x;
inner=stage[first,x,{0,a,b,a*y,b*y,a*z,b*z}];

middle=inner*pair[y]*pair[y/z]*pair[z]/y/z/24//Factor;
middlePole={0,a,b,a^2,b^2,a*b,a*z,b*z,a^2*z,b^2*z,a*b*z};
(* For y-dependent poles with z on its unit circle, reciprocation means
   reciprocal scalar monomial times z, not 1/z. Check explicitly. *)
middleAllowed=Apply[Times,Map[
    y-#&,
    Join[
        middlePole,
        {1/a,1/b,1/a^2,1/b^2,1/(a*b),z/a,z/b,z/a^2,z/b^2,z/(a*b)}
    ]
]];
If[!FreeQ[Cancel[Denominator[middle]/middleAllowed],y],
    Print["Unexpected middle-stage pole."];
    Exit[1]
];
last=stage[middle,y,middlePole];

lastPole={0,a,a^2,a^3,b,b^2,b^3,a*b,a^2*b,a*b^2};
checkPoleList[last,z,lastPole];
answer=stage[last,z,lastPole];
doubleCoefficient=Limit[(1-a*b)^2*answer,b->1/a];
rankTwoCoefficient=a*(a-1)^2*(a^2+a+1)/(a+1)^2;
pairPrediction=a^8*rankTwoCoefficient^2/2;

Print["K_4(a,b,a/b) = ",answer];
Print["lim_(ab -> 1) (1-ab)^2 K_4 = ",doubleCoefficient];
Print["a^8 R_2(a)^2/2 = ",pairPrediction];
Print["Difference = ",Factor[doubleCoefficient-pairPrediction]];
