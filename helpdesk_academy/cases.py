"""Quinze decisões educativas em cinco casos inteiramente fictícios."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Option:
    text: str
    points: int
    feedback: str


@dataclass(frozen=True)
class Step:
    question: str
    hints: tuple[str, str]
    options: tuple[Option, Option, Option]


@dataclass(frozen=True)
class Case:
    title: str
    scenario: str
    steps: tuple[Step, Step, Step]


def option(text, points, feedback):
    return Option(text, points, feedback)


CASES = {
    "dns": Case(
        "DNS / aplicação interna",
        "Uma pessoa em suporte remoto relata que pedidos.demo.invalid não abre. Outras páginas funcionam. O erro fictício é de resolução do nome.",
        (
            Step("Qual é a primeira ação?",
                 ("Determine o alcance do incidente.", "Observe a diferença entre falha de resolução e falha de aplicação."),
                 (option("Reunir erro exato, horários, usuários afetados e estado da conectividade.", 2, "Boa triagem: alcance e reprodução delimitam o diagnóstico."),
                  option("Solicitar reinício antes de registrar detalhes.", 1, "Pode ajudar, mas perde evidências e não delimita o alcance."),
                  option("Alterar servidores DNS corporativos de imediato.", 0, "Mudança de infraestrutura sem evidência e sem aprovação."))),
            Step("O nome falha para um usuário; outro consegue resolver na mesma rede autorizada. Próxima verificação?",
                 ("Compare dados sem alterar configurações.", "Pergunte se a sessão utiliza a rede ou VPN corporativa esperada."),
                 (option("Desativar permanentemente o firewall.", 0, "Medida insegura, sem relação estabelecida com o erro."),
                  option("Revisar conectividade/VPN e comparar resultado de consulta DNS com a configuração aprovada.", 2, "Distingue problema do cliente versus serviço sem alterar o ambiente."),
                  option("Perguntar se outros sites continuam acessíveis.", 1, "Ajuda na conectividade geral, mas não isola a consulta DNS."))),
            Step("A configuração de resolução diverge da referência aprovada. Como finalizar?",
                 ("Não implemente mudanças fora do seu nível de autoridade.", "Registre evidências e teste o resultado após uma correção autorizada."),
                 (option("Trocar o DNS por um servidor público sem consultar ninguém.", 0, "Pode expor consultas e violar políticas internas."),
                  option("Encaminhar ao segundo nível, sem anexar o diagnóstico.", 1, "Escalamento adequado, mas o reprocessamento seria evitável."),
                  option("Documentar divergência, solicitar ajuste autorizado N2 e validar resolução/acesso após mudança.", 2, "Fecha o ciclo de evidência, mudança aprovada e verificação."))),
        ),
    ),
    "api401": Case(
        "API / autenticação HTTP 401",
        "Uma integração fictícia retorna HTTP 401 após renovação planejada das credenciais. As credenciais e payloads são simulados.",
        (
            Step("O que registrar primeiro?",
                 ("401 sugere autenticação, mas a causa precisa de evidência.", "Registre dados técnicos sem segredos."),
                 (option("Solicitar a chave secreta por chat para acelerar.", 0, "Não peça credenciais pelo chat."),
                  option("Registrar status, carimbo de tempo, identificador da requisição e versão da integração; omitir segredos.", 2, "Preserva rastreabilidade com proteção de informações."),
                  option("Registrar somente o código 401.", 1, "É relevante, mas falta contexto para correlação."))),
            Step("O log sintético indica validade expirada do token de teste. Próximo passo?",
                 ("Compare a validade com a referência de tempo.", "Use o processo aprovado de rotação, sem copiar tokens para tickets."),
                 (option("Validar relógio e configuração de renovação, confirmar com o responsável pela integração.", 2, "Investiga causa provável sem manipular credenciais."),
                  option("Repetir pedidos indefinidamente até dar certo.", 0, "Retry indiscriminado pode agravar incidentes e não corrige autenticação."),
                  option("Consultar a documentação aprovada da API.", 1, "Útil; complemente com a verificação da configuração."))),
            Step("Após rotação autorizada, a API responde 200. Como confirmar a recuperação?",
                 ("Um único 200 pode não demonstrar o fluxo completo.", "Valide um teste não destrutivo e o monitoramento."),
                 (option("Encerrar o ticket imediatamente sem validação.", 0, "Não garante recuperação sustentada."),
                  option("Registrar status 200 apenas.", 1, "É evidência parcial."),
                  option("Executar teste autorizado não destrutivo, observar erros/latência e documentar sem tokens.", 2, "Valida resultado e preserva confidencialidade."))),
        ),
    ),
    "vpn": Case(
        "VPN / autenticação multifator",
        "Uma colaboradora fictícia não consegue conectar a VPN após trocar o celular. Outros usuários acessam normalmente.",
        (
            Step("Como iniciar o atendimento?",
                 ("A identidade precisa ser confirmada por procedimento institucional.", "Nunca solicite senha, códigos MFA ou códigos de recuperação."),
                 (option("Validar identidade pelo procedimento autorizado e coletar erro sem segredos.", 2, "Investiga com segurança e proteção da conta."),
                  option("Solicitar senha e código MFA à usuária.", 0, "Nunca compartilhe fatores de autenticação."),
                  option("Perguntar apenas se a internet funciona.", 1, "Boa pergunta inicial, mas insuficiente para o cenário."))),
            Step("O erro fictício indica método MFA antigo. Qual a ação N1/N2?",
                 ("Recuperação da conta é sensível.", "Siga a política de recuperação e a validação formal."),
                 (option("Desabilitar MFA para facilitar o acesso.", 0, "Enfraquece a segurança sem autorização."),
                  option("Conferir requisitos de reenrolamento e abrir escalamento autorizado se necessário.", 2, "Respeita o fluxo seguro e o princípio do privilégio mínimo."),
                  option("Pedir que reinicie o computador.", 1, "Pode eliminar estado temporário, mas não resolve o fator antigo."))),
            Step("O método MFA foi atualizado pela equipe autorizada. Como proceder?",
                 ("Teste a conexão sem solicitar o código de autenticação.", "Documente a ação e mantenha a segurança ativa."),
                 (option("Salvar o novo código de recuperação no ticket.", 0, "Exposição de credencial sensível."),
                  option("Registrar que a configuração mudou, sem teste.", 1, "Parcial; falta evidência de recuperação."),
                  option("Solicitar teste pela própria usuária, verificar conectividade autorizada e documentar sem segredos.", 2, "Valida a solução com o menor acesso possível."))),
        ),
    ),
    "storage": Case(
        "Infraestrutura / armazenamento quase cheio",
        "O painel fictício indica 92% de uso em um volume de aplicação e crescimento de logs. Não há autorização para exclusão.",
        (
            Step("Qual é a primeira ação?",
                 ("Verifique capacidade, tendência e impacto.", "Prefira medições somente leitura antes de alterações."),
                 (option("Apagar logs em massa para liberar espaço.", 0, "Pode destruir evidências e causar indisponibilidade."),
                  option("Confirmar métricas, crescimento, volume afetado, serviços e política de retenção.", 2, "Cria uma linha de base antes de agir."),
                  option("Reiniciar a aplicação imediatamente.", 1, "Não mede tendência nem garante espaço recuperado."))),
            Step("A projeção local indica falta de espaço nas próximas horas. Qual abordagem?",
                 ("Classifique impacto e urgência; avise o responsável.", "Mudança de capacidade ou retenção exige aprovação."),
                 (option("Abrir incidente prioritário com tendência, risco e alternativas de retenção/capacidade autorizadas.", 2, "Escala de modo proporcional e fornece decisão informada."),
                  option("Compactar ou remover arquivos sem checar política.", 0, "Risco de perda e impacto operacional."),
                  option("Apenas encaminhar o alerta sem análise.", 1, "Escala, mas omite contexto útil."))),
            Step("Uma expansão autorizada recuperou capacidade. O que validar?",
                 ("Confira estabilidade e crescimento após a intervenção.", "Documente alteração e limiares de monitoramento."),
                 (option("Aguardar nova falha para saber se resolveu.", 0, "Não valida a recuperação."),
                  option("Registrar apenas o novo total de espaço.", 1, "Métrica parcial; falta tendência."),
                  option("Verificar uso e tendência, saúde do serviço, alertas e registrar prevenção.", 2, "Confirma recuperação e reduz recorrência."))),
        ),
    ),
    "printer": Case(
        "Suporte N2 / fila de impressão",
        "Uma impressora virtual compartilhada de laboratório apresenta fila parada com impacto em três pessoas. Não há conteúdo real de documentos.",
        (
            Step("O que investigar inicialmente?",
                 ("Determine se a falha é individual ou compartilhada.", "Evite abrir documentos; colete fila, erros e estado do serviço."),
                 (option("Inspecionar documentos privados na fila.", 0, "Invasão desnecessária de privacidade."),
                  option("Pedir para todos reinstalarem drivers agora.", 1, "Ação ampla antes de delimitar causa."),
                  option("Confirmar alcance, erros, fila e estado do serviço de impressão sem abrir conteúdo.", 2, "Distingue causa compartilhada de falha local."))),
            Step("A fila comum está bloqueada por um trabalho sintético. Próximo passo?",
                 ("Não remova trabalhos reais sem autorização.", "Confirme impacto e processo de reprocessamento."),
                 (option("Documentar trabalho bloqueado, obter aprovação e coordenar liberação controlada.", 2, "Resolve o bloqueio com controle de mudança e comunicação."),
                  option("Excluir a fila inteira imediatamente.", 0, "Pode perder trabalhos legítimos."),
                  option("Pedir reenvio sem tratar o bloqueio.", 1, "Tentativa parcial que pode aumentar a fila."))),
            Step("A fila foi recuperada após ação autorizada. Como fechar?",
                 ("Use página de teste, não documento real.", "Confirme com os usuários e registre evidências."),
                 (option("Validar página de teste sintética, observar fila e obter confirmação dos usuários afetados.", 2, "Valida recuperação e experiência do usuário."),
                  option("Marcar resolvido sem confirmar.", 0, "Não demonstra recuperação."),
                  option("Verificar apenas que a impressora aparece online.", 1, "Disponibilidade não comprova processamento."))),
        ),
    ),
}
