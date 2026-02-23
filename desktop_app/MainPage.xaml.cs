using System.Net.Http;
using System.IO;

namespace AthenaApp;

public partial class MainPage : ContentPage
{
    // Recomenda-se instanciar o HttpClient apenas uma vez na aplicação
    private static readonly HttpClient _client = new HttpClient();

    public MainPage()
    {
        InitializeComponent();
    }

    private async void OnEnviarClicked(object sender, EventArgs e)
    {
        string pergunta = InputMensagem.Text;
        if (string.IsNullOrWhiteSpace(pergunta)) return;

        // Atualiza a tela com a pergunta do usuário
        ChatHistorico.Text += $"\n\nVocê: {pergunta}\nAthena: ";
        InputMensagem.Text = ""; // Limpa o campo de digitação

        // Rola a tela para baixo
        await ChatScroll.ScrollToAsync(ChatHistorico, ScrollToPosition.End, true);

        // Chama a API
        await LerRespostaAthena(pergunta);
    }

    public async Task LerRespostaAthena(string pergunta)
    {
        try
        {
            // Ajuste o IP conforme necessário (Use 10.0.2.2 no Emulador Android para acessar o localhost do PC)
            string url = $"http://localhost:8000/chat?pergunta={Uri.EscapeDataString(pergunta)}";

            using HttpResponseMessage response = await _client.GetAsync(url, HttpCompletionOption.ResponseHeadersRead);
            response.EnsureSuccessStatusCode();

            using Stream stream = await response.Content.ReadAsStreamAsync();
            using StreamReader reader = new StreamReader(stream);

            // Dica de otimização: Ler blocos de 32 caracteres reduz a carga na UI comparado a ler 1 por 1
            char[] buffer = new char[32]; 
            int bytesRead;

            while ((bytesRead = await reader.ReadAsync(buffer, 0, buffer.Length)) > 0)
            {
                string chunk = new string(buffer, 0, bytesRead);

                // ATENÇÃO: Atualizações de UI DEVEM ocorrer na Main Thread
                MainThread.BeginInvokeOnMainThread(async () =>
                {
                    ChatHistorico.Text += chunk;
                    // Força a rolagem para acompanhar o texto gerado
                    await ChatScroll.ScrollToAsync(ChatHistorico, ScrollToPosition.End, false);
                });
            }
        }
        catch (Exception ex)
        {
            MainThread.BeginInvokeOnMainThread(() =>
            {
                ChatHistorico.Text += $"\n[Erro de Conexão: Certifique-se que o FastAPI está rodando. Detalhe: {ex.Message}]";
            });
        }
    }
}