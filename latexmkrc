$pdf_mode = 1;
$out_dir = 'build';
$aux_dir = 'build';
$bibtex_use = 1;
$max_repeat = 5;

$pdflatex = 'pdflatex -interaction=nonstopmode -file-line-error %O %S';
$bibtex = 'bibtex %O %B';

$clean_ext = 'acn acr alg bbl bcf blg glg glo gls idx ilg ind ist lof lot nav out run.xml snm synctex.gz toc vrb';
