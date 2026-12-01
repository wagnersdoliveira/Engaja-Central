# Cria o repositorio PRIVADO wagnersdoliveira/smart-fitness e envia o projeto (commit 52a97149c ja feito).
# O repositorio original (openGym) fica como "upstream" para puxar atualizacoes depois.
Set-Location E:\Engaja-Central\_repos\smart-fitness
gh auth switch -u wagnersdoliveira
if ((git remote) -contains 'origin' -and -not ((git remote) -contains 'upstream')) { git remote rename origin upstream }
gh repo create wagnersdoliveira/smart-fitness --private --description "Smart Fitness - app de treino e nutricao (baseado no openGym, AGPL-3.0)"
if (-not ((git remote) -contains 'origin')) { git remote add origin https://github.com/wagnersdoliveira/smart-fitness.git }
git push -u origin HEAD:main
Write-Host "--- prova:"; git remote -v; gh repo view wagnersdoliveira/smart-fitness --json name,visibility,url
