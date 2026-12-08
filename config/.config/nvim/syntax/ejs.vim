if exists("b:current_syntax")
  finish
endif

runtime! syntax/html.vim

syntax case match
syntax region ejsCode matchgroup=ejsDelimiter start=/<%\%([%#]\)\@![=_-]\?/ end=/[_-]\?%>/ keepend contains=@htmlJavaScript,ejsInclude
syntax region ejsComment start=/<%#/ end=/[_-]\?%>/ keepend contains=@Spell
syntax match ejsEscape /<%%\|%%>/
syntax keyword ejsInclude include contained
syntax cluster htmlPreproc add=ejsCode,ejsComment,ejsEscape

highlight default link ejsDelimiter PreProc
highlight default link ejsEscape Special
highlight default link ejsComment Comment
highlight default link ejsInclude Function

let b:current_syntax = "ejs"
